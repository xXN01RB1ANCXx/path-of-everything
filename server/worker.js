// Path Of Everything - price server (Cloudflare Worker).
//
// poe.ninja ขอไว้ (1 ม.ค. 2027): อย่าให้เครื่องของผู้ใช้แต่ละคนดึงเอง ให้ดึงที่เซิร์ฟเวอร์ของเราชั่วโมงละครั้ง
// เก็บไว้ แล้วแจกต่อ. ไฟล์นี้ทำแค่นั้น:
//   cron ทุก 5 นาที  ดึงรายชื่อลีกชั่วโมงละครั้ง + ดึงราคา "ลีกเดียว" ที่ครบชั่วโมงแล้ว (กระจายงาน ไม่ยิงเป็นก้อน)
//   GET /v1/leagues.json          {"current":[{name,hardcore}],"ended":[...]}
//   GET /v1/prices/<ลีก>.json      {"league","fetchedAt","types":{"Currency":{"at","data":<คำตอบเดิมของ poe.ninja>}}}
// คำขอของผู้ใช้อ่านจาก KV เท่านั้น ไม่มีทางไปถึง poe.ninja และไม่เก็บข้อมูลของผู้ขอ.
//
// ตาม https://poe.ninja/docs/api : ขอราคาด้วย id ของลีก, ส่ง ETag เดิมไปด้วย (ไม่เปลี่ยน = ไม่ต้องโหลดซ้ำ),
// User-Agent บอกชื่อโปรแกรมกับที่ติดต่อ (ตัวแปร CONTACT ของ Worker).
//
// แผนฟรีให้ CPU น้อยมาก (~10 ms ต่อครั้ง) จึงต่อ bytes ดิบเข้าด้วยกันโดยไม่ parse JSON ของราคาเลย.

const API = "https://poe.ninja/poe2/api/economy";
const EXCHANGE = `${API}/exchange/current/overview`;
const STASH = `${API}/stash/current/item/overview`;
const userAgent = (env) => "PathOfEverything-PriceServer/1.0 (price cache of a free PoE2 overlay"
  + (env.CONTACT ? `; contact: ${env.CONTACT})` : ")");

// ต้องตรงกับ EXCHANGE_TYPES / UNIQUE_TYPES ใน poe_price/client.py (tests/test_client.py เช็คให้)
export const EXCHANGE_TYPES = [
  "Currency", "Fragments", "UncutGems", "LineageSupportGems", "Essences",
  "SoulCores", "Idols", "Runes", "Expedition", "Verisium",
  "Ritual", "Abyss", "Breach", "Delirium", "Forgemarks",
];
export const UNIQUE_TYPES = [
  "UniqueWeapons", "UniqueArmours", "UniqueAccessories", "UniqueFlasks",
  "UniqueCharms", "UniqueJewels", "UniqueSanctumRelics", "UniqueTablets",
];
const TYPES = [...EXCHANGE_TYPES, ...UNIQUE_TYPES];

const HOUR = 3600;
const DAY = 24 * HOUR;
const ROUND = HOUR - 150;       // cron เดินทุก 5 นาที และคลาดได้เล็กน้อย: เผื่อไว้ให้ได้รอบละชั่วโมงพอดี
const RETRY = 30 * 60;          // รายชื่อลีก / ทั้งลีกดึงไม่ได้ -> ลองใหม่
const CONNECTIONS = 6;
const TIMEOUT_MS = 20_000;
const KEEP_PRICES = 7 * DAY;
const SEED_ENDED = ["Forbidden Rites", "HC Forbidden Rites", "Runes of Aldur", "HC Runes of Aldur"];

// state = { leaguesAt, leaguesDue, seen: {ชื่อลีก: เห็นในรายชื่อครั้งล่าสุดเมื่อ}, order: [ชื่อ], due: {ชื่อ: ดึงได้อีกเมื่อ},
//           ids: {ชื่อ: id ที่ใช้ขอราคา}, etags: {ชื่อ: {หมวด: ETag}} }
const STATE = "state";
const priceKey = (league) => `prices:${league.toLowerCase()}`;

const encoder = new TextEncoder();
const isHardcore = (name) => /^hc /i.test(name) || /hardcore/i.test(name);

class Busy extends Error {}  // poe.ninja บอกให้ช้าลง (429) -> หยุดทั้งรอบ

async function get(env, url, etag) {
  const headers = { "User-Agent": userAgent(env), "Accept": "application/json" };
  if (etag) headers["If-None-Match"] = etag;
  const response = await fetch(url, { headers, signal: AbortSignal.timeout(TIMEOUT_MS) });
  if (response.status === 429) throw new Busy("HTTP 429");
  if (response.status !== 200 && !(etag && response.status === 304)) throw new Error(`HTTP ${response.status}`);
  return response;
}

async function refreshLeagues(env, state, now) {
  const list = await (await get(env, `${API}/leagues`)).json();
  const ok = (s) => typeof s === "string" && s && s.length <= 80;
  const leagues = (Array.isArray(list) ? list : []).filter((l) => ok(l?.id) && ok(l.name));
  if (!leagues.length) throw new Error("empty league list");
  state.ids = Object.fromEntries(leagues.map((l) => [l.name, l.id]));
  state.order = Object.keys(state.ids);
  for (const name of state.order) state.seen[name] = now;
  state.leaguesAt = now;
}

/** ลีกที่หายจากรายชื่อครบหนึ่งวันถือว่าจบ (นับจากรายชื่อล่าสุดที่ได้จริง เว็บล่มจึงไม่ทำให้ลีกจบ). */
export function leagueIndex(state) {
  const alive = (name) => state.seen[name] > state.leaguesAt - DAY;
  const entry = (name) => ({ name, hardcore: isHardcore(name) });
  const known = [...new Set([...state.order, ...Object.keys(state.seen)])];
  return {
    current: known.filter(alive).map(entry),
    ended: [...new Set([...known, ...SEED_ENDED])].filter((n) => !alive(n)).map(entry),
  };
}

/** คืน { body, etag }; body = null แปลว่าเหมือนรอบก่อน. */
async function fetchType(env, id, type, oldEtag) {
  const base = UNIQUE_TYPES.includes(type) ? STASH : EXCHANGE;
  const response = await get(env, `${base}?${new URLSearchParams({ league: id, type })}`, oldEtag);
  if (response.status === 304) return { body: null, etag: oldEtag };
  const body = new Uint8Array(await response.arrayBuffer());
  // ไม่ parse ทั้งก้อน แค่กันหน้า HTML / คำตอบขาดครึ่ง
  if (body.length < 2 || body[0] !== 0x7b || body[body.length - 1] !== 0x7d) throw new Error("not a JSON object");
  return { body, etag: response.headers.get("ETag") };
}

/** ดึงทุกหมวด แล้วลองหมวดที่พลาดซ้ำอีกหนึ่งครั้ง. คืน Map(หมวด -> { body, etag }). */
async function fetchAll(env, id, etags) {
  const got = new Map();
  for (let attempt = 0; attempt < 2; attempt++) {
    const queue = TYPES.filter((t) => !got.has(t));
    let busy = null;
    await Promise.all(Array.from({ length: CONNECTIONS }, async () => {
      while (queue.length && !busy) {
        const type = queue.shift();
        try {
          got.set(type, await fetchType(env, id, type, etags[type]));
        } catch (error) {
          console.log(`${id} ${type}: ${error.message}`);
          if (error instanceof Busy) busy = error;
        }
      }
    }));
    if (busy) throw busy;
  }
  return got;
}

/** ต่อทุกหมวดเป็น JSON ก้อนเดียว. index = [[ลำดับหมวด, เริ่ม, ยาว, ดึงเมื่อ], ...] ไว้หยิบหมวดเดิมรอบหน้า. */
export function pack(league, now, parts) {
  const chunks = [];
  const index = [];
  let size = 0;
  const add = (bytes) => { chunks.push(bytes); size += bytes.length; };
  add(encoder.encode(`{"league":${JSON.stringify(league)},"fetchedAt":${now},"types":{`));
  TYPES.forEach((type, i) => {
    const part = parts.get(type);
    if (!part) return;
    add(encoder.encode(`${index.length ? "," : ""}"${type}":{"at":${part.at},"data":`));
    index.push([i, size, part.body.length, part.at]);
    add(part.body);
    add(encoder.encode("}"));
  });
  add(encoder.encode("}}"));
  const blob = new Uint8Array(size);
  let at = 0;
  for (const chunk of chunks) { blob.set(chunk, at); at += chunk.length; }
  return { blob, index };
}

async function refreshPrices(env, state, league, now) {
  const { value, metadata } = await env.PRICES.getWithMetadata(priceKey(league), { type: "arrayBuffer" });
  const old = new Map(((value && metadata?.index) || [])
    .map(([i, start, length, at]) => [TYPES[i], { at, body: new Uint8Array(value, start, length) }]));
  const known = state.etags?.[league] ?? {};
  const etags = Object.fromEntries(Object.entries(known).filter(([type]) => old.has(type)));  // ไม่มีของเดิม = ต้องขอตัวเต็ม
  const got = await fetchAll(env, state.ids?.[league] ?? league, etags);
  if (got.size * 2 < TYPES.length) throw new Error(`only ${got.size} of ${TYPES.length} categories`);
  const parts = new Map();
  for (const type of TYPES) {
    const fresh = got.get(type);
    const before = old.get(type);
    if (fresh) parts.set(type, { at: now, body: fresh.body ?? before.body });
    else if (before && now - before.at < DAY) parts.set(type, before);  // หมวดที่พลาดใช้ของรอบก่อน ถ้ายังไม่เก่าเกินวัน
    if (fresh?.etag) etags[type] = fresh.etag;
    else if (fresh) delete etags[type];
  }
  const { blob, index } = pack(league, now, parts);
  await env.PRICES.put(priceKey(league), blob, { expirationTtl: KEEP_PRICES, metadata: { index } });
  state.etags = { ...state.etags, [league]: etags };
}

export async function tick(env, now) {
  const state = (await env.PRICES.get(STATE, { type: "json" })) ?? { leaguesAt: 0, leaguesDue: 0, seen: {}, order: [], due: {} };
  let changed = false;
  let busy = false;
  if (state.leaguesDue <= now) {
    changed = true;
    try {
      await refreshLeagues(env, state, now);
      state.leaguesDue = now + ROUND;
    } catch (error) {
      console.log(`leagues: ${error.message}`);
      busy = error instanceof Busy;
      state.leaguesDue = now + (busy ? ROUND : RETRY);
    }
  }
  // รอนานสุดไปก่อน; ลีกที่ไม่เคยดึง (due 0) ตามลำดับของ poe.ninja
  const [league] = state.order.filter((name) => (state.due[name] ?? 0) <= now)
    .sort((a, b) => (state.due[a] ?? 0) - (state.due[b] ?? 0));
  if (league && !busy) {
    changed = true;
    try {
      await refreshPrices(env, state, league, now);
      state.due[league] = now + ROUND;
    } catch (error) {
      console.log(`${league}: ${error.message}`);
      busy = error instanceof Busy;
      state.due[league] = now + RETRY;
    }
  }
  if (busy) {  // ถูกบอกให้ช้าลง -> ไม่ถามอะไรอีกเลยหนึ่งรอบ
    state.leaguesDue = Math.max(state.leaguesDue, now + ROUND);
    for (const name of state.order) state.due[name] = Math.max(state.due[name] ?? 0, now + ROUND);
  }
  if (changed) await env.PRICES.put(STATE, JSON.stringify(state));
}

const json = (body, status, maxAge) => new Response(body, {
  status,
  headers: {
    "Content-Type": "application/json; charset=utf-8",
    "Cache-Control": maxAge ? `public, max-age=${maxAge}` : "no-store",
    "X-Content-Type-Options": "nosniff",
  },
});
const problem = (status, error) => json(JSON.stringify({ error }), status, 0);

export async function serve(request, env) {
  if (request.method !== "GET" && request.method !== "HEAD") return problem(405, "GET only");
  const { pathname } = new URL(request.url);
  if (pathname === "/") {
    return new Response("Price server of Path Of Everything, a free overlay for Path of Exile 2.\n"
      + "Price data from https://poe.ninja, fetched once an hour.\n"
      + "This product isn't affiliated with or endorsed by Grinding Gear Games in any way.\n",
    { headers: { "Content-Type": "text/plain; charset=utf-8" } });
  }
  if (pathname === "/v1/leagues.json") {
    const state = await env.PRICES.get(STATE, { type: "json" });
    return state?.leaguesAt ? json(JSON.stringify(leagueIndex(state)), 200, 300) : problem(503, "not ready yet");
  }
  const match = /^\/v1\/prices\/([^/]{1,300})\.json$/.exec(pathname);
  if (match) {
    let league;
    try { league = decodeURIComponent(match[1]); } catch { return problem(400, "bad league name"); }
    if (league.length > 80) return problem(400, "bad league name");
    const body = await env.PRICES.get(priceKey(league), { type: "stream" });
    return body ? json(body, 200, 300) : problem(404, "no prices for this league");
  }
  return problem(404, "not found");
}

export default {
  fetch: serve,
  scheduled: (event, env) => tick(env, Math.floor(Date.now() / 1000)),
};
