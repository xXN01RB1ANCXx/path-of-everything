// เทสต์เซิร์ฟเวอร์ราคา (ไม่ต่อเน็ต): node --test server/worker.test.mjs
import assert from "node:assert/strict";
import { beforeEach, test } from "node:test";
import { EXCHANGE_TYPES, UNIQUE_TYPES, leagueIndex, pack, serve, tick } from "./worker.js";

const TOTAL = EXCHANGE_TYPES.length + UNIQUE_TYPES.length;
const T0 = 1_800_000_000;
const STEP = 300;
const LEAGUES = [{ id: "New", name: "New" }, { id: "HC New", name: "HC New" }, { id: "std-id", name: "Standard" }];

class FakeKV {
  data = new Map();
  puts = 0;
  async get(key, { type }) {
    const found = this.data.get(key);
    if (!found) return null;
    return type === "json" ? JSON.parse(found.value) : found.value;
  }
  async getWithMetadata(key) {
    const found = this.data.get(key);
    return { value: found ? found.value.slice().buffer : null, metadata: found?.metadata ?? null };
  }
  async put(key, value, options = {}) {
    this.puts++;
    if (options.metadata) assert.ok(JSON.stringify(options.metadata).length <= 1024, "metadata over the KV limit");
    this.data.set(key, { value, metadata: options.metadata });
  }
}

let env, calls, answer;

beforeEach(() => {
  env = { PRICES: new FakeKV() };
  calls = [];
  answer = () => null;
  console.log = () => {};
  globalThis.fetch = async (url, { headers }) => {
    const { pathname, searchParams } = new URL(url);
    const call = { pathname, league: searchParams.get("league"), type: searchParams.get("type"), headers };
    calls.push(call);
    const special = answer(call);
    if (special) return special;
    return pathname.endsWith("/leagues") ? Response.json(LEAGUES) : Response.json({ of: `${call.league}/${call.type}`, lines: ["ไทย"] });
  };
});

const prices = async (league) => {
  const response = await serve(new Request(`https://x/v1/prices/${encodeURIComponent(league)}.json`), env);
  return response.status === 200 ? response.json() : response.status;
};
const leagues = async () => (await serve(new Request("https://x/v1/leagues.json"), env)).json();
const run = async (from, seconds) => { for (let t = from; t < from + seconds; t += STEP) await tick(env, t); };

test("first tick reads the league list and the first league, each category once", async () => {
  await tick(env, T0);
  assert.equal(calls.length, 1 + TOTAL);
  const feed = await prices("New");
  assert.equal(feed.league, "New");
  assert.equal(feed.fetchedAt, T0);
  assert.equal(Object.keys(feed.types).length, TOTAL);
  assert.deepEqual(feed.types.UniqueWeapons, { at: T0, data: { of: "New/UniqueWeapons", lines: ["ไทย"] } });
  assert.ok(calls.find((c) => c.type === "UniqueWeapons").pathname.includes("/stash/"));
  assert.ok(calls.find((c) => c.type === "Currency").pathname.includes("/exchange/"));
});

test("over a day every league is asked at most once an hour, one league per tick", async () => {
  const seen = new Map();
  for (let t = T0; t < T0 + 86400; t += STEP) {
    calls = [];
    await tick(env, t);
    const asked = new Set(calls.filter((c) => c.type).map((c) => c.league));
    assert.ok(asked.size <= 1);
    assert.ok(calls.length <= 50, "Cloudflare free plan: 50 subrequests");
    for (const league of asked) {
      const last = seen.get(league);
      if (last) assert.ok(t - last >= 3600, `${league} after ${t - last} s`);
      seen.set(league, t);
    }
  }
  assert.equal(seen.size, LEAGUES.length);
  assert.ok(env.PRICES.puts < 400, `${env.PRICES.puts} KV writes a day (free: 1000)`);
});

test("a user request never reaches poe.ninja", async () => {
  await tick(env, T0);
  calls = [];
  assert.equal(await prices("Nobody"), 404);
  assert.equal((await prices("new")).league, "New");
  await leagues();
  assert.equal(calls.length, 0);
});

test("a failed category is tried twice, then the last good one is kept for a day", async () => {
  await tick(env, T0);
  answer = (c) => (c.type === "Runes" ? new Response("no", { status: 500 }) : null);
  calls = [];
  await run(T0 + STEP, 3600);
  assert.equal(calls.filter((c) => c.league === "New" && c.type === "Runes").length, 2);
  let feed = await prices("New");
  assert.ok(feed.fetchedAt > T0);
  assert.deepEqual(feed.types.Runes, { at: T0, data: { of: "New/Runes", lines: ["ไทย"] } });
  await run(T0 + 3600 + STEP, 86400);
  feed = await prices("New");
  assert.equal(feed.types.Runes, undefined);
  assert.equal(Object.keys(feed.types).length, TOTAL - 1);
});

test("the league id is asked, the league name is served, and the User-Agent has the contact", async () => {
  env.CONTACT = "https://example.test";
  await run(T0, 900);
  assert.ok(calls.some((c) => c.league === "std-id") && !calls.some((c) => c.league === "Standard"));
  assert.equal((await prices("Standard")).types.Runes.data.of, "std-id/Runes");
  assert.ok(calls.every((c) => /^PathOfEverything-PriceServer\/.*contact: https:\/\/example\.test\)$/.test(c.headers["User-Agent"])));
});

test("unchanged categories are not downloaded again", async () => {
  let version = 1;
  answer = (c) => {
    if (!c.type) return null;
    const etag = `W/${c.type === "Runes" ? version : 1}`;
    if (c.headers["If-None-Match"] === etag) return new Response(null, { status: 304 });
    return Response.json({ of: c.type, etag }, { headers: { ETag: etag } });
  };
  await tick(env, T0);
  assert.ok(calls.every((c) => !c.headers["If-None-Match"]));
  version = 2;
  calls = [];
  await run(T0 + STEP, 3600);
  assert.equal(calls.filter((c) => c.league === "New").length, TOTAL);
  const feed = await prices("New");
  assert.equal(Object.keys(feed.types).length, TOTAL);
  assert.deepEqual(feed.types.Runes, { at: feed.fetchedAt, data: { of: "Runes", etag: "W/2" } });
  assert.deepEqual(feed.types.Currency, { at: feed.fetchedAt, data: { of: "Currency", etag: "W/1" } });
  env.PRICES.data.delete("prices:new");  // ของเดิมหาย -> ต้องขอตัวเต็ม ไม่ใช่ 304
  await run(T0 + 3600 + STEP, 3600);
  assert.equal(Object.keys((await prices("New")).types).length, TOTAL);
});

test("broken answers are not stored", async () => {
  await tick(env, T0);
  answer = (c) => (c.type ? new Response("<html>challenge</html>") : null);
  await run(T0 + STEP, 7200);
  assert.equal((await prices("New")).fetchedAt, T0);
});

test("429 stops everything for an hour", async () => {
  await tick(env, T0);
  calls = [];
  answer = () => new Response("", { status: 429 });
  await tick(env, T0 + STEP);
  assert.ok(calls.length <= 6);
  calls = [];
  await run(T0 + 2 * STEP, 3000);
  assert.equal(calls.length, 0);
});

test("a league gone from the list for a day is ended; an outage does not end leagues", async () => {
  await tick(env, T0);
  answer = () => new Response("", { status: 503 });
  await run(T0 + STEP, 2 * 86400);
  assert.deepEqual((await leagues()).current.map((l) => l.name), ["New", "HC New", "Standard"]);
  answer = (c) => (c.pathname.endsWith("/leagues") ? Response.json(LEAGUES.slice(1)) : null);
  await run(T0 + 2 * 86400, 20 * 3600);
  assert.ok(!(await leagues()).ended.some((l) => l.name === "HC New"));
  await run(T0 + 2 * 86400 + 20 * 3600, 30 * 3600);
  const index = await leagues();
  assert.deepEqual(index.current, [{ name: "HC New", hardcore: true }, { name: "Standard", hardcore: false }]);
  assert.ok(index.ended.some((l) => l.name === "New"));
  assert.ok(index.ended.some((l) => l.name === "Forbidden Rites"));
});

test("an old league that comes back is current again", () => {
  const state = { leaguesAt: T0, seen: { "Runes of Aldur": T0 }, order: ["Runes of Aldur"] };
  const index = leagueIndex(state);
  assert.deepEqual(index.current, [{ name: "Runes of Aldur", hardcore: false }]);
  assert.ok(!index.ended.some((l) => l.name === "Runes of Aldur"));
});

test("routes", async () => {
  const status = async (path, init) => (await serve(new Request(`https://x${path}`, init), env)).status;
  assert.equal(await status("/v1/leagues.json"), 503);
  assert.equal(await status("/"), 200);
  assert.equal(await status("/nope"), 404);
  assert.equal(await status("/v1/prices/%E0%A4%A.json"), 400);
  assert.equal(await status(`/v1/prices/${"a".repeat(90)}.json`), 400);
  assert.equal(await status("/", { method: "POST" }), 405);
});

test("pack quotes league names and its index points at the raw bytes", () => {
  const body = new TextEncoder().encode('{"ก":1}');
  const { blob, index } = pack('A "B"', 5, new Map([["Runes", { at: 4, body }]]));
  assert.deepEqual(JSON.parse(new TextDecoder().decode(blob)), { league: 'A "B"', fetchedAt: 5, types: { Runes: { at: 4, data: { ก: 1 } } } });
  const [[, start, length, at]] = index;
  assert.deepEqual([...blob.slice(start, start + length)], [...body]);
  assert.equal(at, 4);
});
