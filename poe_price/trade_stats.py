"""ตารางม็อดของเว็บเทรด PoE2 — สร้างโดย tools/update_trade_stats.py ห้ามแก้ด้วยมือ.

ที่มา: TradeSiteStats.lua ของ Path of Building Community (PoE2) (สัญญาอนุญาต MIT)
ข้อความม็อดเป็นของ Grinding Gear Games. ไฟล์ต้นทางลงวันที่ 2026-12-26, สร้างเมื่อ 2027-01-01.

หนึ่งบรรทัด = "รหัส<TAB>ข้อความ" โดยรหัสคือ "ตัวอักษรกลุ่ม:เลข stat" คั่นด้วยช่องว่าง
(e explicit, i implicit, f fractured, c crafted, n enchant, r rune, d desecrated, s skill)
"""

STATS = """\
efr:554899692	# Charm Slot (Global)
e:1133453872	# Dexterity Requirement
eir:2153364323	# Intelligence Requirement
defir:3325883026	# Life Regeneration per second
e:332337290	# Life Regeneration per second per Socket filled
n:762600725	# Life gained when you Block
den:2122183138	# Mana gained when you Block
er:3441651621	# Physical Damage taken from Attack Hits
e:321765853	# Physical Damage taken from Hits
e:4176970656	# Physical Damage taken on Minion Death
e:3612407781	# Physical damage taken from Projectile Attacks
cefi:3182714256	# Prefix Modifier allowed
e:2833226514	# Strength Requirement
cefir:718638445	# Suffix Modifier allowed
de:243380454	# additional Rare Monsters are spawned from Abysses
de:243380454	# additional Rare Monsters are spawned from Abysses in Map
e:3294218801	# extra pack of Monsters around Vaal Beacons in Map
defr:258119672	# metre to Dodge Roll distance
e:3350232544	# metre to Dodge Roll distance if you haven't Dodge Rolled Recently
e:57896763	# metre to Dodge Roll distance if you've Dodge Rolled Recently
i:2264295449	# metre to Melee Strike Range
e:3273962791	# metres to Melee Strike Range while Unarmed
de:2340699696	# metres to Melee Strike Range with Daggers
e:4186798932	# to # Added Attack Fire Damage per 25 Strength
e:1515531208	# to # Cold Thorns damage
e:1993950627	# to # Fire Thorns damage
de:287294012	# to # Fire Thorns damage per 100 maximum Life
r:757050353	# to # Lightning Thorns damage
cdefr:2881298780	# to # Physical Thorns damage
e:3926910174	# to # added Physical Thorns damage per Runic Plate
cdefinr:803737631	# to Accuracy Rating
cdefr:691932474	# to Accuracy Rating (Local)
r:687156079	# to Accuracy Rating per 1 Item Evasion Rating on Equipped Helmet
e:1488650448	# to Ailment Threshold
defi:809229260	# to Armour
defr:3484657501	# to Armour (Local)
e:763210054	# to Armour and Evasion Rating
r:1197632982	# to Armour per 1 Spirit
e:2831903641	# to Armour per Undead Minion
cdefi:1823942939	# to Ballista Totem Limit
de:2293903600	# to Buried Blade Limit
e:1207006772	# to Deflection Rating per 50 missing Energy Shield
cdefinr:3261801346	# to Dexterity
de:2300185227	# to Dexterity and Intelligence
def:2144192055	# to Evasion Rating
defr:53045048	# to Evasion Rating (Local)
e:3470876581	# to Evasion Rating while on Low Life
cdefinr:328541901	# to Intelligence
e:2157870819	# to Level of Despair Skills
e:3709513762	# to Level of Elemental Weakness Skills
e:3948285912	# to Level of Enfeeble Skills
e:1042153418	# to Level of Temporal Chains Skills
e:3507701584	# to Level of Vulnerability Skills
cef:3035140377	# to Level of all Attack Skills
e:67169579	# to Level of all Chaos Skills
defn:4226189338	# to Level of all Chaos Spell Skills
ei:1078455967	# to Level of all Cold Skills
defn:2254480358	# to Level of all Cold Spell Skills
i:2251279027	# to Level of all Corrupted Skill Gems
e:2061237517	# to Level of all Corrupted Spell Skill Gems
er:805298720	# to Level of all Curse Skills
e:2901213448	# to Level of all Elemental Skills
e:599749213	# to Level of all Fire Skills
defn:591105508	# to Level of all Fire Spell Skills
r:3268281424	# to Level of all Grenade Skill Gems
r:1078570138	# to Level of all Hazard Skill Gems
r:776287420	# to Level of all Herald Skill Gems
er:1147690586	# to Level of all Lightning Skills
defn:1545858329	# to Level of all Lightning Spell Skills
defr:1992191903	# to Level of all Mark Skills
defn:9187492	# to Level of all Melee Skills
cdefn:2162097452	# to Level of all Minion Skills
r:3148103963	# to Level of all Nova Skill Gems
defn:1600707273	# to Level of all Physical Spell Skills
r:2296009672	# to Level of all Plant Skill Gems
def:1202301673	# to Level of all Projectile Skills
den:4283407333	# to Level of all Skills
e:146924886	# to Level of all Skills with a Dexterity requirement
e:2339012908	# to Level of all Skills with a Strength requirement
e:493812998	# to Level of all Skills with an Intelligence requirement
r:1839315243	# to Level of all Slam Skill Gems
cdefr:124131830	# to Level of all Spell Skills
r:1062190843	# to Level of all Storm Skill Gems
r:2305301734	# to Level of all Strike Skill Gems
r:2336703514	# to Level of all Totem Skill Gems
def:239953100	# to Level of all Trap Skills
efr:2148999925	# to Level of all Warcry Skill Gems
efr:653358410	# to Level of all Wind Skill Gems
e:919602716	# to Limit for Cold Skills
cef:1713927892	# to Limit for Elemental Skills
e:605045744	# to Limit for Fire Skills
e:890105549	# to Limit for Lightning Skills
defi:1953405407	# to Maximum Darkness
en:1515657623	# to Maximum Endurance Charges
en:4078695	# to Maximum Frenzy Charges
enr:227523295	# to Maximum Power Charges
cdefir:1181501418	# to Maximum Rage
def:4085211790	# to Shade Limit
defr:2704225257 cdefinr:3981240776	# to Spirit
e:187400278	# to Spirit for each of your empty Charm slots
r:610569665	# to Spirit per 2 Levels
r:1073847159	# to Spirit per Idol socketed in your Equipment
e:4163415912	# to Spirit per Socket filled
e:2694614739	# to Spirit while you have at least 200 Dexterity
e:1282318918	# to Spirit while you have at least 200 Intelligence
e:3044685077	# to Spirit while you have at least 200 Strength
cdefinr:4080418644	# to Strength
de:538848803	# to Strength and Dexterity
de:1535626285	# to Strength and Intelligence
cdefr:915769802	# to Stun Threshold
e:3679769182	# to Stun Threshold per Socket filled
er:183811881	# to Stun and Ailment Threshold
defi:1010044143	# to Trap Limit
cef:350598685	# to Weapon Range
defir:1379411836 cefr:2897413282	# to all Attributes
e:2333085568	# to all Attributes per Level
e:3474271079	# to all Attributes per Socket filled
defir:3489782002	# to maximum Energy Shield
defr:4052037485	# to maximum Energy Shield (Local)
cdefinr:3299347043	# to maximum Life
r:2785209416	# to maximum Life per 8 Armour on Equipped Helmet
e:1188823771	# to maximum Life per Charm
e:150391334	# to maximum Life per Socket filled
cdefinr:1050105434	# to maximum Mana
r:280497929	# to maximum Mana per 2 Item Energy Shield on Equipped Helmet
r:995044379	# to maximum Mana per 3 Item Armour on Equipped Helmet
e:1036267537	# to maximum Mana per Socket filled
cefi:3336230913 eir:774059442	# to maximum Runic Ward
i:962347445	# to maximum Sockets
cdefi:4097212302	# to maximum number of Elemental Infusions
ef:429867172	# to maximum number of Summoned Totems
de:2534271310	# to maximum number of Summoned Totems which cast Spells
de:102379172	# to maximum number of Summoned Totems which use Melee Attacks
r:4253454700	#% Chance to Block
e:931878318	#% Chance to Block per Undead Minion
e:828533480	#% Chance to gain a charge when you kill an enemy
e:2221570601	#% Global chance to Blind Enemies on Hit
ir:2650263616	#% Life Recovery from Flasks also applies to Runic Ward
def:202130147	#% Surpassing Chance to create an additional Fissure
cdef:2840930496	#% Surpassing Chance to gain a Puppet Master stack whenever you use a Command Skill
i:2794334449	#% Surpassing chance for Empowered Slams to cause an Aftershock
de:3950000557	#% Surpassing chance for Mace Slam Skills you use yourself to cause an Aftershock
e:1157523820	#% Surpassing chance for Slam Skills to cause an Aftershock
defr:2045949233	#% Surpassing chance for Slam Skills you use yourself to cause an Aftershock
defin:2321178454	#% Surpassing chance to Pierce a target
defr:2158964500	#% Surpassing chance to extract an additional Impale
def:1347539079	#% Surpassing chance to fire an additional Projectile
defn:3771516363	#% additional Physical Damage Reduction
de:501873429	#% chance for Charms you use to not consume Charges
e:1618482990	#% chance for Energy Shield Recharge to start when you Kill an Enemy
def:311641062	#% chance for Flasks you use to not consume Charges
de:2466011626	#% chance for Lightning Damage with Hits to be Lucky
i:3112931530	#% chance for Lightning Skills to Chain an additional time
e:1356088065	#% chance for Recouped Life or Mana to have #% increased Recoup Speed
ef:3422093970	#% chance for Remnants you pick up to count as picking up an additional Remnant
cde:2749595652	#% chance for Skills to retain 40% of Glory on use
i:1946176676	#% chance for Slam Skills to create Jagged Ground
e:1133346493	#% chance for Spell Damage with Critical Hits to be Lucky
defir:2910761524	#% chance for Spell Skills to fire 2 additional Projectiles
e:4224832423	#% chance for Spell Skills to fire 8 additional Projectiles in a circle
de:599320227	#% chance for Trigger skills to refund half of Energy Spent
e:1359775981	#% chance for an extra packs of Monsters around Vaal Beacons in Map
e:3578019404	#% chance on Shocking Enemies to created Shocked Ground
e:2710292678	#% chance that if you would gain Rage on Hit, you instead gain up to your maximum Rage
e:1009412152	#% chance to Aggravate Bleeding on Hit
er:2438634449	#% chance to Aggravate Bleeding on targets you Critically Hit with Attacks
de:2705185939	#% chance to Aggravate Bleeding on targets you Hit with Attacks
e:1563503803	#% chance to Avoid Chaos Damage from Hits
e:3743375737	#% chance to Avoid Cold Damage from Hits
e:1689729380	#% chance to Avoid Death from Hits
e:42242677	#% chance to Avoid Fire Damage from Hits
e:2889664727	#% chance to Avoid Lightning Damage from Hits
e:2415497478	#% chance to Avoid Physical Damage from Hits
def:318953428	#% chance to Blind Enemies on Hit with Attacks
n:2301191210	#% chance to Blind Enemies on hit
e:3830953767	#% chance to Curse Enemies with Enfeeble on Block
de:446027070	#% chance to Gain Arcane Surge when you deal a Critical Hit
e:78985352	#% chance to Intimidate Enemies for 4 seconds on Hit
ei:3645995347	#% chance to Intimidate enemies in your Presence on kill
e:2544310707	#% chance to Knock Back Bleeding Enemies with Hits
in:2763429652	#% chance to Maim on Hit
def:795138349	#% chance to Poison on Hit
efi:3954735777	#% chance to Poison on Hit with Attacks
e:1493211587	#% chance to Poison on Hit with Spell Damage
enr:3885634897	#% chance to Poison on Hit with this weapon
i:2995685461	#% chance to Sunder Fully Broken Armour on hit
e:3937291366	#% chance to add a Vaal Beacon Unique Monster to the Map
e:3452269808	#% chance to avoid Projectiles
e:4250009622	#% chance to be Poisoned
e:3423694372	#% chance to be inflicted with Bleeding when Hit
defr:4258524206	#% chance to build an additional Combo on Hit
der:2328443419	#% chance to create an additional Remnant
e:2880019685	#% chance to deal your Thorns Damage to Enemies you Hit with Melee Attacks
efi:2523260499	#% chance to double Projectiles of Merging Skills
cdef:933355817	#% chance to gain Archon of Undeath when you create an Offering
cef:3518449420	#% chance to gain Nature's Archon when your Plants Overgrow
e:3451259830	#% chance to gain Onslaught for 3 seconds when you kill an enemy affected by Abyssal Wasting
cef:1881230714	#% chance to gain Onslaught on Killing Hits with this Weapon
ef:3749502527	#% chance to gain Volatility on Kill
e:1752964332	#% chance to gain a Frenzy Charge when you Consume a Corpse
e:3814876985	#% chance to gain a Power Charge on Critical Hit
e:1453197917	#% chance to gain a Power Charge on Hit
e:1940774881	#% chance to gain an additional Crystal from Vaal Beacons in Map
e:504210122	#% chance to gain an additional random Charge when you gain a Charge
defr:2174054121	#% chance to inflict Bleeding
e:458230294	#% chance to inflict Bleeding on Critical Hit with Spells
einr:1519615863	#% chance to inflict Bleeding on Hit
e:3602667353 e:4265906483	#% chance to inflict Exposure on Hit
e:2614251226	#% chance to inflict Withered with Hits against targets affected by Abyssal Wasting
e:3823990000	#% chance to load a bolt into all Crossbow skills on Kill
e:965913123	#% chance to not destroy Corpses when Consuming them
e:19819865	#% chance to revive one of your Persistent Minions when you kill an enemy affected by Abyssal Wasting
de:1949851472	#% chance when a Charm is used to use another Charm without consuming Charges
de:3927679277	#% chance when collecting an Elemental Infusion to gain an additional Elemental Infusion of the same type
e:251272389	#% chance when collecting an Elemental Infusion to gain another different Elemental Infusion
de:2760344900	#% chance when you Reload a Crossbow to be immediate
e:1355293865	#% chance when you Reload an empty clip for that Crossbow skill to not expend Ammunition for 4 seconds
er:1555237944	#% chance when you gain a Charge to gain an additional Charge
defr:2916861134	#% chance when you gain a Frenzy Charge to gain an additional Frenzy Charge
defr:3537994888	#% chance when you gain a Power Charge to gain an additional Power Charge
defr:1228682002	#% chance when you gain an Endurance Charge to gain an additional Endurance Charge
e:543290148	#% chance when you spawn a Remnant for it to be a Power Charge Remnant instead
def:1104825894	#% faster Curse Activation
e:504054855	#% faster Dodge Roll
definr:1782086450	#% faster start of Energy Shield Recharge
defir:624954515	#% increased Accuracy Rating
def:169946467	#% increased Accuracy Rating with Bows
e:700317374	#% increased Amount Recovered
cdef:2158617060	#% increased Archon Buff duration
cdefnr:280731498	#% increased Area of Effect
cdefi:1840985759	#% increased Area of Effect for Attacks
e:434750362	#% increased Area of Effect for Attacks per 10 Intelligence
e:3481736410	#% increased Area of Effect if you've Killed Recently
defr:153777645	#% increased Area of Effect of Curses
cdefn:2866361420	#% increased Armour
cdefn:1062208444	#% increased Armour (Local)
def:2637470878	#% increased Armour Break Duration
cdefn:3321629045	#% increased Armour and Energy Shield
cdefn:2451402625	#% increased Armour and Evasion
r:1392112423	#% increased Armour and Evasion Rating while on Low Runic Ward
de:1015576579	#% increased Armour from Equipped Body Armour
defr:3523867985	#% increased Armour, Evasion and Energy Shield
def:2523933828	#% increased Armour, Evasion and Energy Shield from Equipped Shield
r:2829985691	#% increased Armour, Evasion and Energy Shield while your Companion is in your Presence
ei:1207554355	#% increased Arrow Speed
cdef:2843214518	#% increased Attack Damage
r:2077615515	#% increased Attack Damage against Rare or Unique Enemies
de:2879725899	#% increased Attack Damage while Surrounded
e:2462683918	#% increased Attack Damage while not on Low Mana
de:4246007234	#% increased Attack Damage while on Low Life
cdefir:681332047	#% increased Attack Speed
cdefnr:210067635	#% increased Attack Speed (Local)
r:3203854378	#% increased Attack Speed if you have Blocked Recently
e:889691035	#% increased Attack Speed per 10 Dexterity
e:720908147	#% increased Attack Speed per 20 Dexterity
e:324579579	#% increased Attack Speed per 20 Spirit
e:2241560081	#% increased Attack Speed per 25 Dexterity
e:2055963604	#% increased Attack Speed while Leeching
de:314741699	#% increased Attack Speed while a Rare or Unique Enemy is in your Presence
cef:325171970	#% increased Attack Speed while missing Runic Ward
e:4145314483	#% increased Attack Speed while on Full Mana
de:299996	#% increased Attack Speed while your Companion is in your Presence
def:3759735052	#% increased Attack Speed with Bows
def:1135928777	#% increased Attack Speed with Crossbows
def:3283482523	#% increased Attack Speed with Quarterstaves
def:1165163804	#% increased Attack Speed with Spears
e:2672805335	#% increased Attack and Cast Speed
e:3910614548	#% increased Attack and Cast Speed if you've summoned a Totem Recently
defn:3639275092	#% increased Attribute Requirements
e:3143208761	#% increased Attributes
e:2513318031	#% increased Attributes per Socket filled
defi:1459321413	#% increased Bleeding Duration
def:1585769763	#% increased Blind Effect
def:4147897060	#% increased Block chance
cdefnr:2481353198	#% increased Block chance (Local)
e:3583542124	#% increased Block chance against Projectiles
e:2531622767	#% increased Block chance per 100 total Item Armour on Equipped Armour Items
e:3239849486	#% increased Block chance while Sprinting
r:3087034595	#% increased Block chance while your Companion is in your Presence
i:1803308202	#% increased Bolt Speed
i:2115536152	#% increased Broken Stance Magnitude
cdefinr:2891184298	#% increased Cast Speed
ef:145581225	#% increased Cast Speed during any Mana Flask Effect
de:1518586897	#% increased Cast Speed for each different Non-Instant Spell you've Cast Recently
e:1174076861	#% increased Cast Speed if you've dealt a Critical Hit Recently
e:34174842	#% increased Cast Speed per 20 Spirit
de:656291658	#% increased Cast Speed when on Full Life
de:1136768410	#% increased Cast Speed when on Low Life
de:1914226331	#% increased Cast Speed while on Full Mana
e:892489594	#% increased Chance to be afflicted by Ailments when Hit
cdefi:736967255	#% increased Chaos Damage
i:4004011170	#% increased Chaos Damage for each Corrupted Item Equipped
e:3196823591	#% increased Charges gained
e:388617051	#% increased Charges per use
defir:3585532255	#% increased Charm Charges gained
defi:1389754388	#% increased Charm Effect Duration
def:3485067555	#% increased Chill Duration on Enemies
cdef:3291658075	#% increased Cold Damage
cde:1002535626	#% increased Cold Damage if you've collected a Cold Infusion in the past 8 seconds
cdefinr:1004011302	#% increased Cooldown Recovery Rate
defi:1544773869	#% increased Cooldown Recovery Rate for Grenade Skills
def:3417757416	#% increased Cooldown Recovery Rate for throwing Traps
e:1571268546	#% increased Corrupted Charms effect duration
der:263495202	#% increased Cost Efficiency
def:3350279336	#% increased Cost Efficiency of Attacks
e:2369495153	#% increased Cost Efficiency of Skills if you've consumed a Power Charge Recently
e:1397301201	#% increased Cost Efficiency of Skills used by Totems
e:2650053239	#% increased Cost of Skills for each 200 total Mana Spent Recently
cdefn:3556824919	#% increased Critical Damage Bonus
cdef:3714003708	#% increased Critical Damage Bonus for Attack Damage
e:23669307	#% increased Critical Damage Bonus if you've consumed a Power Charge Recently
e:4164870816	#% increased Critical Damage Bonus per Power Charge
e:2408983956	#% increased Critical Damage Bonus while Shocked
def:2456523742	#% increased Critical Damage Bonus with Spears
cdef:2375316951 defr:587431675	#% increased Critical Hit Chance
de:1045789614	#% increased Critical Hit Chance against Marked Enemies
cdefi:2194114101	#% increased Critical Hit Chance for Attacks
cdefnr:737908626	#% increased Critical Hit Chance for Spells
e:2856328513	#% increased Critical Hit Chance if you haven't dealt a Critical Hit Recently
de:2069915863	#% increased Critical Hit chance with Ambushing Skills
cdef:274716455	#% increased Critical Spell Damage Bonus
e:2972244965	#% increased Critical Spell Damage Bonus per Critical Hit you've dealt with Spells Recently
def:3192728503	#% increased Crossbow Reload speed
de:2830644599	#% increased Culling Strike Threshold
defr:3824372849	#% increased Curse Duration
defnr:2353576063	#% increased Curse Magnitudes
en:2154246560	#% increased Damage
def:2301718443	#% increased Damage against Enemies with Fully Broken Armour
e:3120508478	#% increased Damage against Immobilised Enemies
e:3388405805	#% increased Damage for each type of Elemental Ailment on Enemy
def:2118708619	#% increased Damage if you have Consumed a Corpse Recently
de:3491867636	#% increased Damage if you have used a skill from Ready Stance Recently
de:967627487	#% increased Damage over Time
e:1855381243	#% increased Damage over Time per 100 maximum Life
e:1019020209	#% increased Damage per Curse on you
e:3399499561	#% increased Damage per Minion
r:3151560620	#% increased Damage per each different Companion in your Presence
i:3691641145	#% increased Damage taken
e:3117350999	#% increased Damage while Channelling
e:310246444	#% increased Damage while Leeching
def:2440073079	#% increased Damage while Shapeshifted
de:2504304878	#% increased Damage while at least 5 Buried Blades are in your Presence
er:1513447578	#% increased Damage while on Low Life
er:1482170859	#% increased Damage while on Low Mana
de:2543331226	#% increased Damage while you have a Totem
def:627767961	#% increased Damage while you have an active Charm
de:693180608	#% increased Damage while your Companion is in your Presence
def:4245807640	#% increased Damage with Ambushing Skills
cdef:1241625305	#% increased Damage with Bow Skills
def:4188894176	#% increased Damage with Bows
def:427684353	#% increased Damage with Crossbows
def:3586984690	#% increased Damage with Daggers
def:1852872083	#% increased Damage with Hits against Rare and Unique Enemies
e:4015438188	#% increased Damage with Hits against targets in your Presence
def:1181419800	#% increased Damage with Maces
def:2518900926	#% increased Damage with Plant Skills
def:4045894391	#% increased Damage with Quarterstaves
def:2696027455	#% increased Damage with Spears
def:83050999	#% increased Damage with Swords
e:2037855018	#% increased Damage with Unarmed Attacks
def:1594812856	#% increased Damage with Warcries
e:1949833742	#% increased Daze Buildup
def:3659499601	#% increased Decay inflicted
e:1969228249	#% increased Decay inflicted per 100 maximum Life
der:3040571529	#% increased Deflection Rating
er:1382805233	#% increased Deflection Rating while moving
e:586037801	#% increased Desecrated Modifier magnitudes
cdef:4139681126	#% increased Dexterity
e:2541588185	#% increased Duration (Charm)
e:1256719186	#% increased Duration (Flask)
def:1692879867	#% increased Duration of Bleeding on You
ei:2920970371	#% increased Duration of Curses on you
cdef:1829102168	#% increased Duration of Damaging Ailments on Enemies
de:2604619892	#% increased Duration of Elemental Ailments on Enemies
def:1062710370	#% increased Duration of Ignite, Shock and Chill on Enemies
e:3841138199	#% increased Duration of Poisons you inflict when you've consumed a Frenzy Charge Recently
e:4075649078	#% increased Effect of Arcane Surge on you per ten percent missing Mana
e:3078574625	#% increased Effect of Expedition Remnants in Map
e:461663422	#% increased Effect of Jewel Socket Passive Skills containing Corrupted Magic Jewels
e:3128077011	#% increased Effect of Jewel Socket Passive Skills containing Corrupted Rare Jewels
r:1519474779	#% increased Effect of Non-Damaging Ailments on you
def:4234573345	#% increased Effect of Notable Passive Skills in Radius
cef:1443502073	#% increased Effect of Prefixes
ef:2692607668	#% increased Effect of Puppet Master
e:3078574625	#% increased Effect of Remnants in Area
cdef:1060572482	#% increased Effect of Small Passive Skills in Radius
cef:2475221757	#% increased Effect of Suffixes
cdefi:712554801	#% increased Effect of your Mark Skills
e:2895378479	#% increased Effectiveness of Rare Breach Monsters in Map
e:997712883	#% increased Electrocute Buildup
e:1875900720	#% increased Electrocution Duration
defir:3544800472	#% increased Elemental Ailment Threshold
cdef:3141070085	#% increased Elemental Damage
defnr:387439868	#% increased Elemental Damage with Attacks
e:1170174456	#% increased Endurance Charge Duration
e:2839036860	#% increased Endurance, Frenzy and Power Charge Duration
cdefn:4015621042	#% increased Energy Shield
cdefir:2339757871	#% increased Energy Shield Recharge Rate
de:1079292660	#% increased Energy Shield Recharge Rate if you've Blocked Recently
e:2408276841	#% increased Energy Shield Recharge Rate per 4 Strength
e:988575597	#% increased Energy Shield Recovery rate
der:1195319608	#% increased Energy Shield from Equipped Body Armour
defr:3174700878	#% increased Energy Shield from Equipped Focus
cdefn:2106365538	#% increased Evasion Rating
cdefn:124859000	#% increased Evasion Rating (Local)
de:3509362078	#% increased Evasion Rating from Equipped Body Armour
e:1073310669	#% increased Evasion Rating if you have been Hit Recently
e:1040569494	#% increased Evasion Rating if you've Dodge Rolled Recently
er:88817332	#% increased Evasion Rating when on Full Life
e:1586136369	#% increased Evasion Rating while Sprinting
cdefn:1999113824	#% increased Evasion and Energy Shield
e:3039133122	#% increased Expedition Explosive Area of Effect in Map
ei:1539368271	#% increased Expedition Explosive Placement Range
ei:1539368271	#% increased Expedition Explosive Placement Range in Map
ei:3289828378	#% increased Expedition Explosive Radius
ei:3289828378	#% increased Expedition Explosive Radius in Map
e:2905096233	#% increased Expedition Monster Rarity in Map
er:3666934677 ef:57434274	#% increased Experience gain
ef:57434274	#% increased Experience gain in Map
e:1465017524	#% increased Experience gained per 5 Player levels
def:3196512240	#% increased Explicit Chaos Modifier magnitudes
def:3206904707	#% increased Explicit Cold Modifier magnitudes
def:2393315299	#% increased Explicit Critical Modifier magnitudes
def:231689132	#% increased Explicit Elemental Damage Modifier magnitudes
def:3574578302	#% increased Explicit Fire Modifier magnitudes
def:3624940721	#% increased Explicit Lightning Modifier magnitudes
def:3514984677	#% increased Explicit Mana Modifier magnitudes
def:1335369947	#% increased Explicit Physical Modifier magnitudes
cef:1972391381	#% increased Explicit Resistance Modifier magnitudes
def:363924732	#% increased Explicit Speed Modifier magnitudes
cdefr:2074866941	#% increased Exposure Effect
cdefr:3962278098	#% increased Fire Damage
cdef:3858572996	#% increased Fire Damage if you've collected a Fire Infusion in the past 8 seconds
definr:2968503605	#% increased Flammability Magnitude
defi:1836676211	#% increased Flask Charges gained
def:3741323227	#% increased Flask Effect Duration
def:51994685	#% increased Flask Life Recovery rate
def:1412217137	#% increased Flask Mana Recovery rate
definr:473429811	#% increased Freeze Buildup
de:232701452	#% increased Freeze Buildup if you've consumed an Power Charge Recently
e:1614925008	#% increased Freeze Buildup inflicted on Parried targets
def:1697447343	#% increased Freeze Buildup with Quarterstaves
e:1073942215	#% increased Freeze Duration on Enemies
defn:3780644166	#% increased Freeze Threshold
cdef:1177404658	#% increased Global Armour, Evasion and Energy Shield
e:933768533	#% increased Global Armour, Evasion and Energy Shield per Socket filled
er:2695354435	#% increased Global Evasion Rating when on Low Life
cdef:1310194496	#% increased Global Physical Damage
defr:3143918757	#% increased Glory generation
def:1869147066	#% increased Glory generation for Banner Skills
ef:1276056105	#% increased Gold found in Map (Gold Piles)
e:1133965702	#% increased Gold found in this Area
ef:1276056105	#% increased Gold found in this Area (Gold Piles)
de:3131442032	#% increased Grenade Damage
de:2880337602	#% increased Hazard Area of Effect
e:69016033	#% increased Hazard Critical Damage Bonus
e:2519878906	#% increased Hazard Critical Hit Chance
def:1697951953	#% increased Hazard Damage
de:4122972282	#% increased Hazard Immobilisation buildup
de:3274422940	#% increased Ice Crystal Life
e:1086147743	#% increased Ignite Duration on Enemies
definr:3791899485	#% increased Ignite Magnitude
der:330530785	#% increased Immobilisation Buildup
de:1365966703	#% increased Immobilisation Buildup with Ambushing Skills
e:3893409915	#% increased Immobilisation buildup against targets affected by Abyssal Wasting
def:859094198	#% increased Impale Magnitude
cdef:656461285	#% increased Intelligence
def:565784293	#% increased Knockback Distance
der:310945763	#% increased Life Cost Efficiency
def:4009879772	#% increased Life Flask Charges gained
e:1261982764	#% increased Life Recovered
defi:821241191	#% increased Life Recovery from Flasks
e:3240073117	#% increased Life Recovery rate
e:3193713651	#% increased Life Recovery rate per 5% missing Unreserved Life
de:2116424886	#% increased Life Regeneration Rate while moving
cdefnr:44972811	#% increased Life Regeneration rate
de:1261076060	#% increased Life Regeneration rate during Effect of any Life Flask
e:774600046	#% increased Life Regeneration rate per Soul
e:3084372306	#% increased Life Regeneration rate while Surrounded
er:2310741722	#% increased Life and Mana Recovery from Flasks
e:2736592050	#% increased Life and Mana Regeneration Rate
def:1263695895	#% increased Light Radius
cdefi:2231156303	#% increased Lightning Damage
cde:797289402	#% increased Lightning Damage if you've collected a Lightning Infusion in the past 8 seconds
ef:1714706956	#% increased Magic Pack Size
de:4043376133	#% increased Magnitude of Abyssal Wasting you inflict
cdef:1303248024	#% increased Magnitude of Ailments you inflict
defir:3166958180	#% increased Magnitude of Bleeding you inflict
e:828179689	#% increased Magnitude of Chill you inflict
e:2004772241	#% increased Magnitude of Critical Weakness inflicted
defr:1381474422	#% increased Magnitude of Damaging Ailments you inflict
def:440490623	#% increased Magnitude of Damaging Ailments you inflict with Critical Hits
cde:3621874554	#% increased Magnitude of Elemental Ailments you inflict with Spells
de:916833363	#% increased Magnitude of Ignite if you've consumed an Endurance Charge Recently
e:4253949808	#% increased Magnitude of Ignite inflicted with this weapon
cde:4259875040	#% increased Magnitude of Impales inflicted with Spells
er:782230869	#% increased Magnitude of Non-Damaging Ailments you inflict
defir:2487305362	#% increased Magnitude of Poison you inflict
e:1864159246	#% increased Magnitude of Poison you inflict on targets that are not Poisoned
e:4025030804	#% increased Magnitude of Poison you inflict per Shade you have
e:120969026	#% increased Magnitude of Poison you inflict while Poisoned
de:324210709	#% increased Magnitude of Shock if you've consumed a Frenzy Charge Recently
definr:2527686725	#% increased Magnitude of Shock you inflict
de:2725205297	#% increased Magnitude of Unholy Might buffs you grant
cdef:4101445926	#% increased Mana Cost Efficiency
de:3396435291	#% increased Mana Cost Efficiency if you have Dodge Rolled Recently
r:2876843277	#% increased Mana Cost Efficiency if you haven't Dodge Rolled Recently
de:179271999	#% increased Mana Cost Efficiency of Channelling Skills
r:553018427	#% increased Mana Cost Efficiency of Command Skills
e:2945444968	#% increased Mana Cost Efficiency of Curses
e:519646095	#% increased Mana Cost Efficiency of Skills used by Totems
def:2653231923	#% increased Mana Cost Efficiency of Spells
def:3590792340	#% increased Mana Flask Charges gained
e:1811130680	#% increased Mana Recovered
defi:2222186378	#% increased Mana Recovery from Flasks
r:1779262102	#% increased Mana Recovery rate while your Companion is in your Presence
cdefinr:789117908	#% increased Mana Regeneration Rate
e:1659564104	#% increased Mana Regeneration Rate if you've dealt a Critical Hit Recently
e:4191816293	#% increased Mana Regeneration Rate per 10 Reserved Spirit
e:1895238057	#% increased Mana Regeneration Rate while Surrounded
de:1327522346	#% increased Mana Regeneration Rate while moving
de:3308030688	#% increased Mana Regeneration Rate while stationary
ir:4169430079	#% increased Maximum Life for each Corrupted Item Equipped
e:2702182380	#% increased Maximum Life per Socket filled
e:332217711	#% increased Maximum Life per socketed Grand Spectrum
e:911712882	#% increased Maximum Mana per Socket filled
def:1002362373	#% increased Melee Damage
e:2677352961	#% increased Melee Damage against Heavy Stunned enemies
def:3028809864	#% increased Melee Damage if you've dealt a Projectile Attack Hit in the past eight seconds
ein:548198834	#% increased Melee Strike Range with this weapon
ef:1718147982	#% increased Minion Accuracy Rating
cde:3526763442	#% increased Minion Damage per different Command Skill used in the past 15 seconds
cde:999511066	#% increased Minion Duration
def:1913583994	#% increased Monster Attack Speed
def:2488361432	#% increased Monster Cast Speed
def:1890519597	#% increased Monster Damage
def:2306522833	#% increased Monster Movement Speed
cdefinr:2250533757	#% increased Movement Speed
defir:2590797182	#% increased Movement Speed Penalty from using Skills while moving
der:227374493	#% increased Movement Speed Penalty while Readied
r:2703838669	#% increased Movement Speed per 15 Spirit, up to a maximum of 40% Other Modifiers to Movement Speed except for Sprinting do not apply
e:1541516339	#% increased Movement Speed per Frenzy Charge
er:3393547195	#% increased Movement Speed when on Full Life
r:649025131	#% increased Movement Speed when on Low Life
defr:3107707789	#% increased Movement Speed while Sprinting
r:3639405795	#% increased Movement Speed while Sprinting per Persistent Minion
e:610276769	#% increased Movement Speed while affected by an Ailment
e:2288454660	#% increased Movement Speed while in Stealth
e:890040946	#% increased Pack Size for Monsters around Vaal Beacons in Map
en:2017682521	#% increased Pack Size in Map
def:3401186585	#% increased Parried Debuff Duration
deir:818877178	#% increased Parried Debuff Magnitude
def:1569159338	#% increased Parry Damage
cdefnr:1509134228	#% increased Physical Damage
def:3473929743	#% increased Pin Buildup
er:3985867204	#% increased Pin Duration
defr:2011656677	#% increased Poison Duration
def:3301100256	#% increased Poison Duration on you
e:3872306017	#% increased Power Charge Duration
cdefnr:101878827	#% increased Presence Area of Effect
def:1839076647	#% increased Projectile Damage
def:3596695232	#% increased Projectile Damage if you've dealt a Melee Hit in the past eight seconds
i:3398402065	#% increased Projectile Range
defr:3759663284	#% increased Projectile Speed
e:3359797958	#% increased Projectile Speed for Spell Skills
ei:535217483	#% increased Projectile Speed with this Weapon
e:624534143	#% increased Quantity of Breach Splinters dropped by Breach Monsters in Area
e:624534143	#% increased Quantity of Breach Splinters dropped by Breach Monsters in Map
e:1083387327	#% increased Quantity of Expedition Logbooks dropped by Runic Monsters
e:1083387327	#% increased Quantity of Expedition Logbooks dropped by Runic Monsters in Map
cefnr:3175163625	#% increased Quantity of Gold Dropped by Slain Enemies
e:2778285247	#% increased Quantity of Hiveblood found in Map
e:3119172063	#% increased Quantity of Items dropped by Map Bosses
e:2390685262	#% increased Quantity of Items found in Map
e:1457896329	#% increased Quantity of Waystones dropped by Map Bosses
e:2777224821	#% increased Quantity of Waystones found in Map
e:472809816	#% increased Quantity of Wombgifts found in Map
def:2416650879	#% increased Rage Cost Efficiency
e:21824003	#% increased Rarity of Items Dropped by Enemies killed with a Critical Hit
e:4255069232	#% increased Rarity of Items dropped by Map Bosses
cdefinr:3917489142	#% increased Rarity of Items found
e:1602191394 e:2261942307	#% increased Rarity of Items found Your other Modifiers to Rarity of Items found do not apply
en:2306002879	#% increased Rarity of Items found in Map
e:313223231	#% increased Rarity of Items found per Socket filled
e:2929867083	#% increased Rarity of Items found when on Low Life
e:173226756	#% increased Recovery rate
de:710476746	#% increased Reload speed
de:3413635271	#% increased Reservation Efficiency of Companion Skills
de:1697191405	#% increased Reservation Efficiency of Herald Skills
cdefr:1805633363	#% increased Reservation Efficiency of Minion Skills
e:1350127730	#% increased Reservation Efficiency of Remnant Skills
ef:2587176568	#% increased Reservation Efficiency of Skills
e:49738426	#% increased Reservation Efficiency of Skills per Idol in your Equipment
e:2308632835	#% increased Reservation Efficiency of Skills which create Undead Minions
e:3304468325	#% increased Reservation Efficiency of Totem Skills
cefr:830161081	#% increased Runic Ward
ceir:2392260628	#% increased Runic Ward Regeneration Rate
r:2441825294	#% increased Runic Ward Regeneration Rate while Sprinting
def:2745872050	#% increased Sand Disk Travel Distance
def:2401517567	#% increased Shade duration
def:3668351662	#% increased Shock Duration
cdefnr:3377888098	#% increased Skill Effect Duration
de:1365232741	#% increased Skill Effect Duration for Grenade Skills
r:4065951768	#% increased Skill Effect Duration for Plant Skills
denr:970213192	#% increased Skill Speed
r:2203195791	#% increased Skill Speed for each Corrupted Item Equipped
de:3313255158	#% increased Skill Speed if you've consumed a Frenzy Charge Recently
def:918325986	#% increased Skill Speed while Shapeshifted
ef:1631992509	#% increased Skill Speed while in Storm Skills you use yourself
e:2725099819	#% increased Skill Speed while on Full Mana
cdefinr:924253255	#% increased Slowing Potency of Debuffs on You
cdefnr:2974417149	#% increased Spell Damage
ef:1014398896	#% increased Spell Damage during any Flask Effect
e:2818518881	#% increased Spell Damage per 10 Intelligence
e:2412053423	#% increased Spell Damage per 10 Spirit
e:2075618365	#% increased Spell Damage per 10 Unreserved Spirit
de:3491815140	#% increased Spell Damage per 100 Maximum Life
de:1850249186	#% increased Spell Damage per 100 maximum Mana
de:3176481473	#% increased Spell Damage while on Full Energy Shield
de:4136346606	#% increased Spell Damage while wielding a Melee Weapon
r:4063732952	#% increased Spell Damage while your Companion is in your Presence
de:1373860425	#% increased Spell Damage with Spells that cost Life
def:2768835289	#% increased Spell Physical Damage
e:347220474	#% increased Spell damage for each 200 total Mana you have Spent Recently
defir:1416406066 defnr:3984865854	#% increased Spirit
e:3581035970	#% increased Spirit Reservation Efficiency of Buff Skills per 100 Maximum Life
de:53386210	#% increased Spirit Reservation Efficiency of Skills
r:2247017114	#% increased Spirit for each Corrupted Item Equipped
e:1430165758	#% increased Spirit per socketed Grand Spectrum
en:3836551197	#% increased Stack size of Simulacrum Splinters found in Area
en:3836551197	#% increased Stack size of Simulacrum Splinters found in Map
cdef:734614379	#% increased Strength
e:295075366	#% increased Strength Requirement
defi:239367161	#% increased Stun Buildup
def:872504239	#% increased Stun Buildup with Maces
def:748522257	#% increased Stun Duration
er:2511217560	#% increased Stun Recovery
defin:680068163	#% increased Stun Threshold
def:1405298142	#% increased Stun Threshold if you haven't been Stunned Recently
r:751944209	#% increased Stun Threshold if you've been Stunned Recently
def:1911237468	#% increased Stun Threshold while Parrying
de:909236563	#% increased Surrounded Area of Effect
n:3138466258	#% increased Tablets found in Area
r:915264788	#% increased Thorns Critical Hit Chance
defn:1315743832	#% increased Thorns damage
e:806994543	#% increased Thorns damage if you've consumed an Endurance Charge Recently
def:3851254963	#% increased Totem Damage
e:2639983772	#% increased Totem Damage per Curse on you
e:2357996603	#% increased Totem Duration
def:686254215	#% increased Totem Life
cdef:3374165039	#% increased Totem Placement speed
def:2941585404	#% increased Trap Damage
de:3037553757	#% increased Warcry Buff Effect
def:4159248054	#% increased Warcry Cooldown Recovery Rate
cdefn:1316278494	#% increased Warcry Speed
e:1791136590	#% increased Weapon Damage per 10 Strength
efn:3233599707	#% increased Weapon Swap Speed
defr:3973629633	#% increased Withered Magnitude
e:482932755	#% increased additional Life Loss from Corrupted Blood
def:2112395885	#% increased amount of Life Leeched
e:3843204146	#% increased amount of Life Leeched if you've consumed a Frenzy Charge Recently
e:2898517796	#% increased amount of Magic Chests
def:2839066308	#% increased amount of Mana Leeched
e:798469000	#% increased amount of Rare Chests
def:1200678966	#% increased bonuses gained from Equipped Quiver
e:2793222406	#% increased bonuses gained from Equipped Rings
e:3129377932	#% increased bonuses gained from Equipped Rings and Amulets
def:1745542449	#% increased bonuses gained from Shapeshifting forms
ef:513747733	#% increased bonuses gained from left Equipped Ring
ef:3885501357	#% increased bonuses gained from right Equipped Ring
e:2514439422	#% increased chance Vaal Beacon Chests are Rare in Map
e:632698321	#% increased chance Vaal Beacons summon additional Monsters in Map
e:2789248444	#% increased chance for Abyssal monsters in Map to have Abyssal Modifiers
e:1710200734	#% increased chance for Desecrated Currency from Abysses in Map
de:3481083201	#% increased chance to Poison
defnr:293638271	#% increased chance to Shock
def:1772247089	#% increased chance to inflict Ailments
e:2760643568	#% increased chance to inflict Ailments against Enemies affected by Abyssal Wasting
de:242637938	#% increased chance to inflict Bleeding
de:218095694	#% increased damage with Shades
def:548070846	#% increased duration of Ailments on you
defir:2103650854	#% increased effect of Arcane Surge on you
cdef:1180552088	#% increased effect of Archon Buffs on you
defir:1879206848	#% increased effect of Fully Broken Armour
e:1292410993	#% increased effect of Small Passive Skills
cef:2081918629	#% increased effect of Socketed Augment Items
er:704409219	#% increased effect of Socketed Runes
e:4065505214	#% increased effect of Socketed Soul Cores
e:1366840608	#% increased maximum Charges
e:878697053	#% increased maximum Divinity
e:2189090852	#% increased maximum Divinity per Corrupted Item Equipped
cdefn:2482852589	#% increased maximum Energy Shield
cdefir:983749596	#% increased maximum Life
cdefir:2748665614	#% increased maximum Mana
cefi:4273473110	#% increased maximum Runic Ward
i:3051490307	#% increased number of Expedition Explosives
e:2624927319	#% increased number of Monster Packs
e:2694800111	#% increased number of Rare Expedition Monsters in Area
e:2694800111	#% increased number of Rare Expedition Monsters in Map
ei:4219583418	#% increased quantity of Artifacts dropped by Monsters
ei:4219583418	#% increased quantity of Expedition Artifacts dropped by Monsters in Map
der:2363593824	#% increased speed of Recoup Effects
defr:2663359259	#% increased total Power counted by Warcries
e:1803659985	#% less Armour, Evasion and Energy Shield
e:1274947822	#% less Damage
e:67637087	#% less Damage taken if you have not been Hit Recently
e:130984807	#% less Damage taken of each Elemental Damage Type per matching Adaptation
e:3749630567	#% less Flask Charges used
r:762761075	#% less Mana Regeneration Rate
e:2146799605	#% less Movement Speed
e:3156445245	#% less Movement and Skill Speed per Dodge Roll in the past 20 seconds
e:785351631	#% less Poison Duration
e:537850431	#% less Spirit
def:3796523155	#% less effect of Curses on Monsters
e:1633735772 r:1020945697	#% less maximum Life
e:3045154261	#% less maximum Mana
e:2423248184	#% less minimum Physical Attack Damage
def:3376488707	#% maximum Player Resistances
e:964903593	#% more Armour from Equipped Body Armour
er:412462523	#% more Attack Damage
e:2939415499	#% more Curse Magnitudes
e:1264234372	#% more Damage against Heavy Stunned Enemies
e:3867758038	#% more Energy Shield Recharge Rate while on Low Energy Shield
e:3896179999	#% more Freeze Duration on Enemies
e:1953229354 i:586872261	#% more Ignite duration
e:1972661424	#% more Life Flask Recovery
e:1726753705	#% more Life Recovered
e:3626423489	#% more Life Regeneration Rate
e:3076544644	#% more Mana Recovery from Flasks
def:95249895	#% more Monster Life
e:886931978	#% more Recovery if used while on Low Life
e:3276224428	#% more Recovery if used while on Low Mana
e:1545988421	#% more Spell Cold Damage
cdef:2886964002 cdef:3217704906 cdef:586295982	#% more Spell Damage
de:1471804875	#% more Spell Damage while wielding a Melee Weapon
de:2473828449	#% more Spell Damage with Spells that cost Life
e:1727490735 e:2819922232	#% more Spell Fire Damage
e:3353271318	#% more Spell Physical Damage
e:3735888493	#% more maximum Physical Attack Damage
der:3972229254	#% of Armour also applies to Chaos Damage
r:2191621386	#% of Armour also applies to Chaos Damage while on full Energy Shield
r:1947060170	#% of Armour also applies to Cold Damage
defir:3362812763	#% of Armour also applies to Elemental Damage
e:2759547262	#% of Armour also applies to Elemental Damage per 5% Chance to Deflect that Hit
er:3897831687	#% of Armour also applies to Fire Damage
r:2200571612	#% of Armour also applies to Lightning Damage
ei:889764165	#% of Blood Loss on enemies Leeched as Life on Killing Blow
r:4217453078	#% of Chaos Damage from Hits taken as Damage of a random Element
e:2678930256	#% of Chaos damage you prevent when Hit Recouped as Life and Mana during effect
e:2369960685	#% of Charges consumed by used Charms are granted to your Life Flasks
e:2020463573	#% of Charges consumed by used Life Flasks are granted to your Charms
e:1686824704	#% of Cold Damage Converted to Lightning Damage
e:1189760108	#% of Cold Damage from Hits taken as Fire Damage
cef:3679418014	#% of Cold Damage taken Recouped as Life
e:2342939473	#% of Current Energy Shield also grants Elemental Damage reduction
e:2319832234	#% of Damage Taken Recouped as Life, Mana and Energy Shield
e:3918757604	#% of Damage from Deflected Hits is taken from Damageable Companion's Life before you
er:1150343007	#% of Damage from Hits is taken from your Damageable Companion's Life before you
cdef:54812069	#% of Damage from Hits is taken from your Spectres' Life before you
e:240994661	#% of Damage from Hits is taken from your nearest Shade's Life before you
e:2762445213	#% of Damage from Hits is taken from your nearest Totem's Life before you
cdefir:458438597	#% of Damage is taken from Mana before Life
e:679019978	#% of Damage is taken from Mana before Life while not on Low Mana
cdefinr:1444556985	#% of Damage taken Recouped as Life
defn:472520716	#% of Damage taken Recouped as Mana
er:2448633171	#% of Damage taken bypasses Energy Shield
e:3598623697	#% of Damage taken during effect Recouped as Life
e:3471443885	#% of Damage taken from Deflected Hits Recouped as Life
eir:1311130924	#% of Damage taken from Hits bypasses Energy Shield if Energy Shield is below half
e:4158776678	#% of Damage with Werewolf and Ice Fragment Skills Converted to Lightning Damage
e:2295988214	#% of Elemental Damage Converted to Chaos Damage
e:210092264	#% of Elemental Damage Converted to Cold Damage
e:40154188	#% of Elemental Damage Converted to Fire Damage
e:289540902	#% of Elemental Damage Converted to Lightning Damage
e:2776884566	#% of Elemental Damage is taken from Mana before Life
de:2896115339	#% of Elemental Damage taken Recouped as Energy Shield
ef:3348123876	#% of Elemental Damage taken Recouped as Life
e:1175213674	#% of Elemental damage from Hits taken as Chaos damage
e:1909899819	#% of Evasion Rating also grants Chaos Damage reduction
ef:2733471571	#% of Evasion Rating also grants Elemental Damage reduction
e:3503160529	#% of Fire Damage Converted to Cold Damage
e:3205239847	#% of Fire Damage from Hits taken as Physical Damage
e:228082522	#% of Fire Damage prevented Recouped as Life
cef:1742651309	#% of Fire Damage taken Recouped as Life
e:2772033465	#% of Fire damage Converted to Lightning damage
e:4108426433	#% of Fire damage taken as Cold damage
i:462041840	#% of Flask Recovery applied Instantly
de:3561837752	#% of Leech is Instant
e:3658708511	#% of Life Leeched from targets affected by Abyssal Wasting is Instant
e:2694936384	#% of Life Loss from Hits is prevented, then that much Life is lost over 4 seconds instead
e:1559012627	#% of Life Recovery from Flasks also applies to Mana
e:2109189637	#% of Lightning Damage Converted to Chaos Damage
ei:3627052716	#% of Lightning Damage Converted to Cold Damage
e:3375859421	#% of Lightning Damage from Hits taken as Fire Damage
cef:2970621759	#% of Lightning Damage taken Recouped as Life
e:3198708642	#% of Lightning damage taken as Cold damage
e:546201303	#% of Mana Leeched from targets affected by Abyssal Wasting is Instant
e:3559405923	#% of Mana Recovery from Flasks also applies to Life
e:2458962764	#% of Maximum Life Converted to Energy Shield
er:1092987622	#% of Melee Physical Damage taken reflected to Attacker
e:2869634113	#% of Non-Fire Damage is taken as Fire damage
e:2089152298	#% of Parry Physical Damage Converted to Cold Damage
cef:4129825612	#% of Physical Damage from Hits taken as Chaos Damage
e:3342989455	#% of Physical Damage from Hits taken as Fire Damage
der:1374654984	#% of Physical Damage prevented Recouped as Life
e:4228756144	#% of Physical Damage taken as Chaos Damage
e:1004468512	#% of Physical Damage taken as Fire Damage
e:70760090	#% of Physical damage dealt by your Hits causes Blood Loss
e:425242359	#% of Physical damage from Hits taken as Lightning damage
de:321970274	#% of Physical damage taken as Lightning damage while Blocking
e:2503377690	#% of Recovery applied Instantly
cdefir:2480498143	#% of Skill Mana Costs Converted to Life Costs
e:782941180	#% of Spell Damage Leeched as Life
dei:3544050945	#% of Spell Mana Cost Converted to Life Cost
e:1753977518	#% of Thorns Damage Leeched as Life
e:3190121041	#% of Volatility Physical Damage Taken as Cold Damage
e:2285766967	#% of damage taken from enemies with an Open Weakness Recouped as Life
e:4287671144	#% of your Base Life Regeneration is granted to Allies in your Presence
ef:2712223935	#% reduced Armour Break taken
defi:1570770415	#% reduced Charm Charges used
def:1874553720	#% reduced Chill Duration on you
e:1478653032	#% reduced Effect of Chill on you
i:1745952865	#% reduced Elemental Ailment Duration on you
i:1443060084	#% reduced Enemy Stun Threshold
defi:644456512	#% reduced Flask Charges used
def:2160282525	#% reduced Freeze Duration on you
def:986397080	#% reduced Ignite Duration on you
e:1269971728	#% reduced Magnitude of Ignite on you
e:474294393	#% reduced Mana Cost of Skills
def:99927264	#% reduced Shock duration on you
de:3839676903	#% reduced Slowing Potency of Debuffs on You if you've used a Charm Recently
der:3407849389	#% reduced effect of Curses on you
er:3801067695	#% reduced effect of Shock on you
e:3122852693	#% to Block Chance while holding a Focus
deir:1702195217	#% to Block chance
e:400688688	#% to Block chance per 10% of maximum Mana you have
cdefinr:2923486259	#% to Chaos Resistance
r:138373935	#% to Chaos Resistance for each Corrupted Item Equipped
e:1123023256	#% to Chaos Resistance per Socket filled
cdefinr:4220027924	#% to Cold Resistance
def:3393628375	#% to Cold and Chaos Resistances
ei:4277795662	#% to Cold and Lightning Resistances
e:2381897042	#% to Cold and Lightning Resistances per Equipped Item with a Fire Resistance Modifier
definr:2694482655	#% to Critical Damage Bonus
cdefr:518292764	#% to Critical Hit Chance
cdefinr:3372524247	#% to Fire Resistance
e:38301299	#% to Fire Resistance while on Low Life
cdef:3399401168	#% to Fire Spell Critical Hit Chance
def:378817135	#% to Fire and Chaos Resistances
ei:2915988346	#% to Fire and Cold Resistances
e:4032948616	#% to Fire and Cold Resistances per Equipped Item with a Lightning Resistance Modifier
ei:3441501978	#% to Fire and Lightning Resistances
e:3753008264	#% to Fire and Lightning Resistances per Equipped Item with a Cold Resistance Modifier
cdefinr:1671376347	#% to Lightning Resistance
def:3465022881	#% to Lightning and Chaos Resistances
cdef:1301765461	#% to Maximum Chaos Resistance
cdefinr:3676141501	#% to Maximum Cold Resistance
cdefnr:4095671657	#% to Maximum Fire Resistance
cdefnr:1011760251	#% to Maximum Lightning Resistance
cefi:2039822488	#% to Maximum Quality
der:3655769732	#% to Quality of all Skills
e:791835907	#% to Spell Critical Hit Chance
der:2715190555	#% to Thorns Critical Hit Chance
e:3613173483	#% to Unarmed Melee Attack Critical Hit Chance
definr:2901986750	#% to all Elemental Resistances
e:2593644209	#% to all Elemental Resistances per Power Charge
e:2136270435	#% to all Elemental Resistances per Rune in your Equipment
e:242161915	#% to all Elemental Resistances per socketed Grand Spectrum
definr:1978899297	#% to all Maximum Elemental Resistances
i:3100523498	#% to all Resistances for each Corrupted Item Equipped
dei:569299859	#% to all maximum Resistances
defn:480796730	#% to maximum Block chance
r:3617372509	#% to maximum Block chance if you've Blocked a Hit with a Blocking Skill Recently
e:233359425	+# maximum Rage for each time you've used a Skill that Requires Glory in the past 6 seconds, up to 5 times
e:3302775221	+# maximum Rage if you've used a Skill that Requires Glory in the past 20 seconds
cdef:1484026495	+# maximum stacks of Puppet Master
r:282990844	+# to Deflection Rating per 10 maximum Runic Ward
e:448592698|8	+# to Level of all Alchemist's Boon Skills
e:448592698|208	+# to Level of all Ancestral Cry Skills
e:448592698|21	+# to Level of all Ancestral Warrior Totem Skills
e:448592698|98	+# to Level of all Arc Skills
e:448592698|249	+# to Level of all Arcane Parry Skills
e:448592698|11	+# to Level of all Archmage Skills
e:448592698|119	+# to Level of all Arctic Armour Skills
e:448592698|237	+# to Level of all Arctic Howl Skills
e:448592698|135	+# to Level of all Armour Breaker Skills
e:448592698|174	+# to Level of all Armour Piercing Rounds Skills
e:448592698|86	+# to Level of all Artillery Ballista Skills
e:448592698|5	+# to Level of all Attrition Skills
e:448592698|30	+# to Level of all Ball Lightning Skills
e:448592698|242	+# to Level of all Barkskin Skills
e:448592698|100	+# to Level of all Barrage Skills
e:448592698|67	+# to Level of all Barrier Invocation Skills
e:448592698|12	+# to Level of all Berserk Skills
e:448592698|265	+# to Level of all Blade Conduit Skills
e:448592698|248	+# to Level of all Blade Plunge Skills
e:448592698|284	+# to Level of all Blade Vortex Skills
e:448592698|276	+# to Level of all Blade of Night Skills
e:448592698|63	+# to Level of all Blasphemy Skills
e:448592698|3	+# to Level of all Blink Skills
e:448592698|178	+# to Level of all Blood Hunt Skills
e:448592698|272	+# to Level of all Blood Rage Skills
e:448592698|192	+# to Level of all Bloodhound's Mark Skills
e:448592698|250	+# to Level of all Bloodied Blade Skills
e:448592698|145	+# to Level of all Bone Cage Skills
e:448592698|31	+# to Level of all Bone Offering Skills
e:448592698|163	+# to Level of all Boneshatter Skills
e:448592698|107	+# to Level of all Bonestorm Skills
e:448592698|238	+# to Level of all Briarpatch Skills
e:448592698|1	+# to Level of all Cast on Critical Skills
e:448592698|2	+# to Level of all Cast on Dodge Skills
e:448592698|215	+# to Level of all Cast on Elemental Ailment Skills
e:448592698|65	+# to Level of all Cast on Freeze Skills
e:448592698|66	+# to Level of all Cast on Ignite Skills
e:448592698|69	+# to Level of all Cast on Minion Death Skills
e:448592698|64	+# to Level of all Cast on Shock Skills
e:448592698|7	+# to Level of all Charge Regulation Skills
e:448592698|256	+# to Level of all Charged Slash Skills
e:448592698|55	+# to Level of all Charged Staff Skills
e:448592698|289	+# to Level of all Cloak of Darkness Skills
e:448592698|26	+# to Level of all Cluster Grenade Skills
e:448592698|281	+# to Level of all Cluster Trap Skills
e:448592698|286	+# to Level of all Cobra Lash Skills
e:448592698|76	+# to Level of all Combat Frenzy Skills
e:448592698|37	+# to Level of all Comet Skills
e:448592698|269	+# to Level of all Concussive Trap Skills
e:448592698|82	+# to Level of all Conductivity Skills
e:448592698|159	+# to Level of all Contagion Skills
e:448592698|283	+# to Level of all Contingency Plan Skills
e:448592698|202	+# to Level of all Convalescence Skills
e:448592698|232	+# to Level of all Cross Slash Skills
e:448592698|203	+# to Level of all Cull The Weak Skills
e:448592698|252	+# to Level of all Cyclone Skills
e:448592698|58	+# to Level of all Dark Effigy Skills
e:448592698|70	+# to Level of all Defiance Banner Skills
e:448592698|46	+# to Level of all Despair Skills
e:448592698|78	+# to Level of all Detonate Dead Skills
e:448592698|273	+# to Level of all Detonate Skills
e:448592698|56	+# to Level of all Detonating Arrow Skills
e:448592698|234	+# to Level of all Devour Skills
e:448592698|177	+# to Level of all Disengage Skills
e:448592698|4	+# to Level of all Dread Banner Skills
e:448592698|293	+# to Level of all Duplicity Skills
e:448592698|158	+# to Level of all Earthquake Skills
e:448592698|247	+# to Level of all Earthrend Skills
e:448592698|84	+# to Level of all Earthshatter Skills
e:448592698|258	+# to Level of all Echoing Strikes Skills
e:448592698|290	+# to Level of all Eclipse Skills
e:448592698|110	+# to Level of all Electrocuting Arrow Skills
e:448592698|271	+# to Level of all Electrocution Trap Skills
e:448592698|6	+# to Level of all Elemental Conflux Skills
e:448592698|72	+# to Level of all Elemental Invocation Skills
e:448592698|196	+# to Level of all Elemental Sundering Skills
e:448592698|216	+# to Level of all Elemental Weakness Skills
e:448592698|149	+# to Level of all Ember Fusillade Skills
e:448592698|43	+# to Level of all Emergency Reload Skills
e:448592698|134	+# to Level of all Enfeeble Skills
e:448592698|253	+# to Level of all Engage Skills
e:448592698|230	+# to Level of all Entangle Skills
e:448592698|165	+# to Level of all Escape Shot Skills
e:448592698|139	+# to Level of all Essence Drain Skills
e:448592698|239	+# to Level of all Eternal Rage Skills
e:448592698|274	+# to Level of all Ethereal Knives Skills
e:448592698|261	+# to Level of all Eviscerate Skills
e:448592698|168	+# to Level of all Explosive Grenade Skills
e:448592698|92	+# to Level of all Explosive Shot Skills
e:448592698|184	+# to Level of all Explosive Spear Skills
e:448592698|18	+# to Level of all Eye of Winter Skills
e:448592698|155	+# to Level of all Falling Thunder Skills
e:448592698|189	+# to Level of all Fangs of Frost Skills
e:448592698|243	+# to Level of all Feral Invocation Skills
e:448592698|225	+# to Level of all Ferocious Roar Skills
e:448592698|268	+# to Level of all Fire Trap Skills
e:448592698|57	+# to Level of all Fireball Skills
e:448592698|29	+# to Level of all Firestorm Skills
e:448592698|229	+# to Level of all Flame Breath Skills
e:448592698|162	+# to Level of all Flame Wall Skills
e:448592698|15	+# to Level of all Flameblast Skills
e:448592698|80	+# to Level of all Flammability Skills
e:448592698|142	+# to Level of all Flash Grenade Skills
e:448592698|13	+# to Level of all Flicker Strike Skills
e:448592698|207	+# to Level of all Forge Hammer Skills
e:448592698|206	+# to Level of all Fortifying Cry Skills
e:448592698|173	+# to Level of all Fragmentation Rounds Skills
e:448592698|95	+# to Level of all Freezing Mark Skills
e:448592698|118	+# to Level of all Freezing Salvo Skills
e:448592698|270	+# to Level of all Freezing Trap Skills
e:448592698|157	+# to Level of all Frost Bomb Skills
e:448592698|211	+# to Level of all Frost Darts Skills
e:448592698|45	+# to Level of all Frost Wall Skills
e:448592698|140	+# to Level of all Frostbolt Skills
e:448592698|169	+# to Level of all Frozen Locus Skills
e:448592698|224	+# to Level of all Furious Slam Skills
e:448592698|231	+# to Level of all Fury of the Mountain Skills
e:448592698|41	+# to Level of all Galvanic Rounds Skills
e:448592698|89	+# to Level of all Gas Arrow Skills
e:448592698|104	+# to Level of all Gas Grenade Skills
e:448592698|28	+# to Level of all Gathering Storm Skills
e:448592698|124	+# to Level of all Ghost Dance Skills
e:448592698|93	+# to Level of all Glacial Bolt Skills
e:448592698|166	+# to Level of all Glacial Cascade Skills
e:448592698|182	+# to Level of all Glacial Lance Skills
e:448592698|294	+# to Level of all Gladiator's Prowess Skills
e:448592698|288	+# to Level of all Grim Bargain Skills
e:448592698|129	+# to Level of all Grim Feast Skills
e:448592698|257	+# to Level of all Haemorrhage Skills
e:448592698|40	+# to Level of all Hailstorm Rounds Skills
e:448592698|23	+# to Level of all Hammer of the Gods Skills
e:448592698|62	+# to Level of all Hand of Chayula Skills
e:448592698|120	+# to Level of all Herald of Ash Skills
e:448592698|186 e:448592698|199	+# to Level of all Herald of Blood Skills
e:448592698|121	+# to Level of all Herald of Ice Skills
e:448592698|75	+# to Level of all Herald of Plague Skills
e:448592698|122	+# to Level of all Herald of Thunder Skills
e:448592698|34	+# to Level of all Hexblast Skills
e:448592698|150	+# to Level of all High Velocity Rounds Skills
e:448592698|81	+# to Level of all Hypothermia Skills
e:448592698|153	+# to Level of all Ice Nova Skills
e:448592698|116	+# to Level of all Ice Shards Skills
e:448592698|61	+# to Level of all Ice Shot Skills
e:448592698|103	+# to Level of all Ice Strike Skills
e:448592698|210	+# to Level of all Ice-Tipped Arrows Skills
e:448592698|151	+# to Level of all Incendiary Shot Skills
e:448592698|99	+# to Level of all Incinerate Skills
e:448592698|137	+# to Level of all Infernal Cry Skills
e:448592698|263	+# to Level of all Intimidate Skills
e:448592698|205	+# to Level of all Iron Ward Skills
e:448592698|291	+# to Level of all Jagged Edge Skills
e:448592698|167	+# to Level of all Killing Palm Skills
e:448592698|77	+# to Level of all Leap Slam Skills
e:448592698|156	+# to Level of all Lightning Arrow Skills
e:448592698|19	+# to Level of all Lightning Conduit Skills
e:448592698|172	+# to Level of all Lightning Rod Skills
e:448592698|181	+# to Level of all Lightning Spear Skills
e:448592698|47	+# to Level of all Lightning Warp Skills
e:448592698|68	+# to Level of all Lingering Illusion Skills
e:448592698|244	+# to Level of all Living Bomb Skills
e:448592698|233	+# to Level of all Lunar Assault Skills
e:448592698|236	+# to Level of all Lunar Blessing Skills
e:448592698|126	+# to Level of all Magma Barrier Skills
e:448592698|27	+# to Level of all Magnetic Salvo Skills
e:448592698|125	+# to Level of all Mana Remnants Skills
e:448592698|53	+# to Level of all Mana Tempest Skills
e:448592698|60	+# to Level of all Mantra of Destruction Skills
e:448592698|114	+# to Level of all Molten Blast Skills
e:448592698|300	+# to Level of all Molten Forge Skills
e:448592698|212	+# to Level of all Mortar Cannon Skills
e:448592698|292	+# to Level of all Nightmare Skills
e:448592698|280	+# to Level of all Null Trap Skills
e:448592698|228	+# to Level of all Oil Barrage Skills
e:448592698|54	+# to Level of all Oil Grenade Skills
e:448592698|138	+# to Level of all Orb of Storms Skills
e:448592698|74	+# to Level of all Overwhelming Presence Skills
e:448592698|105	+# to Level of all Pain Offering Skills
e:448592698|112	+# to Level of all Perfect Strike Skills
e:448592698|255	+# to Level of all Perforate Skills
e:448592698|175	+# to Level of all Permafrost Bolts Skills
e:448592698|275	+# to Level of all Pestilent Volley Skills
e:448592698|123	+# to Level of all Plague Bearer Skills
e:448592698|25	+# to Level of all Plasma Blast Skills
e:448592698|267	+# to Level of all Poison Trap Skills
e:448592698|171	+# to Level of all Poisonburst Arrow Skills
e:448592698|221	+# to Level of all Pounce Skills
e:448592698|188	+# to Level of all Primal Strikes Skills
e:448592698|90	+# to Level of all Profane Ritual Skills
e:448592698|213	+# to Level of all Projected Mirage Skills
e:448592698|127	+# to Level of all Raging Spirits Skills
e:448592698|48	+# to Level of all Rain of Arrows Skills
e:448592698|262	+# to Level of all Rain of Steel Skills
e:448592698|97	+# to Level of all Raise Zombie Skills
e:448592698|191	+# to Level of all Rake Skills
e:448592698|222	+# to Level of all Rampage Skills
e:448592698|176	+# to Level of all Rapid Assault Skills
e:448592698|115	+# to Level of all Rapid Shot Skills
e:448592698|204	+# to Level of all Ravenous Swarm Skills
e:448592698|9	+# to Level of all Reaper's Invocation Skills
e:448592698|254	+# to Level of all Rending Dash Skills
e:448592698|113	+# to Level of all Resonating Shield Skills
e:448592698|299	+# to Level of all Rhoa Mount Skills
e:448592698|217	+# to Level of all Rolling Magma Skills
e:448592698|164	+# to Level of all Rolling Slam Skills
e:448592698|10	+# to Level of all Sacrifice Skills
e:448592698|251	+# to Level of all Sand Scour Skills
e:448592698|297	+# to Level of all Sandblast Skills
e:448592698|240	+# to Level of all Savage Fury Skills
e:448592698|130	+# to Level of all Scavenged Plating Skills
e:448592698|287	+# to Level of all Scrap Collector Skills
e:448592698|264	+# to Level of all Seething Metal Skills
e:448592698|33	+# to Level of all Seismic Cry Skills
e:448592698|277	+# to Level of all Shadow Assault Skills
e:448592698|278	+# to Level of all Shadow Extraction Skills
e:448592698|73	+# to Level of all Shard Scavenger Skills
e:448592698|38	+# to Level of all Shattering Palm Skills
e:448592698|133	+# to Level of all Shield Charge Skills
e:448592698|91	+# to Level of all Shield Wall Skills
e:448592698|296	+# to Level of all Shock and Awe Skills
e:448592698|117	+# to Level of all Shockburst Shards Skills
e:448592698|42	+# to Level of all Shockchain Arrow Skills
e:448592698|136	+# to Level of all Shockwave Totem Skills
e:448592698|266	+# to Level of all Shroud Skills
e:448592698|51	+# to Level of all Siege Ballista Skills
e:448592698|24	+# to Level of all Siege Cascade Skills
e:448592698|214	+# to Level of all Siphon Elements Skills
e:448592698|88	+# to Level of all Siphoning Strike Skills
e:448592698|141	+# to Level of all Skeletal Arsonist Skills
e:448592698|16	+# to Level of all Skeletal Brute Skills
e:448592698|17	+# to Level of all Skeletal Cleric Skills
e:448592698|101	+# to Level of all Skeletal Frost Mage Skills
e:448592698|50	+# to Level of all Skeletal Reaver Skills
e:448592698|160 e:448592698|161	+# to Level of all Skeletal Sniper Skills
e:448592698|32	+# to Level of all Skeletal Storm Mage Skills
e:448592698|295	+# to Level of all Skewer Skills
e:448592698|260	+# to Level of all Slicing Winds Skills
e:448592698|111	+# to Level of all Snap Skills
e:448592698|147	+# to Level of all Snipe Skills
e:448592698|79	+# to Level of all Sniper's Mark Skills
e:448592698|109	+# to Level of all Solar Orb Skills
e:448592698|245	+# to Level of all Soul Extraction Skills
e:448592698|22	+# to Level of all Soul Offering Skills
e:448592698|154	+# to Level of all Spark Skills
e:448592698|194	+# to Level of all Spear of Solaris Skills
e:448592698|180	+# to Level of all Spearfield Skills
e:448592698|226	+# to Level of all Spell Totem Skills
e:448592698|20	+# to Level of all Spiral Volley Skills
e:448592698|298	+# to Level of all Spirits of Solerai Skills
e:448592698|143	+# to Level of all Staggering Palm Skills
e:448592698|39	+# to Level of all Stampede Skills
e:448592698|195	+# to Level of all Storm Lance Skills
e:448592698|94	+# to Level of all Storm Wave Skills
e:448592698|59	+# to Level of all Stormblast Bolts Skills
e:448592698|146	+# to Level of all Stormcaller Arrow Skills
e:448592698|200	+# to Level of all Summon Spectre Skills
e:448592698|49	+# to Level of all Sunder Skills
e:448592698|36	+# to Level of all Supercharged Slam Skills
e:448592698|193 e:448592698|201	+# to Level of all Tamed Companion Skills
e:448592698|144	+# to Level of all Tempest Bell Skills
e:448592698|106	+# to Level of all Tempest Flurry Skills
e:448592698|14	+# to Level of all Temporal Chains Skills
e:448592698|235	+# to Level of all Thrashing Vines Skills
e:448592698|185	+# to Level of all Thunderous Leap Skills
e:448592698|223	+# to Level of all Thunderstorm Skills
e:448592698|71	+# to Level of all Time of Need Skills
e:448592698|44	+# to Level of all Tornado Shot Skills
e:448592698|218	+# to Level of all Tornado Skills
e:448592698|209	+# to Level of all Toxic Domain Skills
e:448592698|108	+# to Level of all Toxic Growth Skills
e:448592698|198	+# to Level of all Trail of Caltrops Skills
e:448592698|197	+# to Level of all Trinity Skills
e:448592698|183	+# to Level of all Twister Skills
e:448592698|170	+# to Level of all Unearth Skills
e:448592698|152	+# to Level of all Vaulting Impact Skills
e:448592698|148	+# to Level of all Vine Arrow Skills
e:448592698|246	+# to Level of all Viper Strike Skills
e:448592698|285	+# to Level of all Viper's Bite Skills
e:448592698|52	+# to Level of all Volcanic Fissure Skills
e:448592698|219	+# to Level of all Volcano Skills
e:448592698|87	+# to Level of all Voltaic Grenade Skills
e:448592698|96	+# to Level of all Voltaic Mark Skills
e:448592698|83	+# to Level of all Vulnerability Skills
e:448592698|241	+# to Level of all Walking Calamity Skills
e:448592698|131	+# to Level of all War Banner Skills
e:448592698|85	+# to Level of all Wave of Frost Skills
e:448592698|301	+# to Level of all Weaver's Trap Skills
e:448592698|35	+# to Level of all Whirling Assault Skills
e:448592698|279	+# to Level of all Whirling Blades Skills
e:448592698|179	+# to Level of all Whirling Slash Skills
e:448592698|187	+# to Level of all Whirlwind Lance Skills
e:448592698|282	+# to Level of all Whispers of the Damned Skills
e:448592698|102	+# to Level of all Wind Blast Skills
e:448592698|128	+# to Level of all Wind Dancer Skills
e:448592698|190	+# to Level of all Wind Serpent's Fury Skills
e:448592698|227	+# to Level of all Wing Blast Skills
e:448592698|132	+# to Level of all Withering Presence Skills
e:448592698|220	+# to Level of all Wolf Pack Skills
e:448592698|259	+# to Level of all Worldcutter Skills
r:2838678452	+# to Stun Threshold per 10 maximum Runic Ward
e:904670092	+# to maximum Fire Infusions
def:1054098949	+#% Monster Elemental Resistances
e:2593651571	+#% to all Elemental Resistances per Socket filled
er:1291132817	+1 to Armour per Strength
e:1345486764	+1 to Maximum Spirit per # Maximum Life
e:3481131474	+1% to Maximum Cold Resistance per Blue Support Gem Socketed
e:3810671395	+1% to Maximum Fire Resistance per Red Support Gem Socketed
e:4155166839	+1% to Maximum Lightning Resistance per Green Support Gem Socketed
e:2134207902	+100% of Armour also applies to Lightning Damage
e:4231559485	-# second to base Energy Shield Recharge delay
e:153446468	-# seconds to Minion Revival timer when you cast Bunkerbuster
r:162036024	1% increased Energy Shield Recharge Rate per # maximum Runic Ward
e:3452816629	1% more Unarmed Damage per # Strength
r:2231410646	A random Skill that requires Glory generates #% of its maximum Glory when your Marks Activate
de:1388221282	Abyss Cracks have #% chance to spawn all Monsters as at least Magic
de:4157613372	Abyss Pits have #% chance to spawn all Monsters as at least Magic
de:4256531808	Abyss Pits in Area are twice as likely to have Rewards
de:4256531808	Abyss Pits in Map are twice as likely to have Rewards
de:2975078312	Abyssal Monsters grant #% increased Experience
e:664606484	Abyssal Monsters have #% increased Effectiveness for each closed Pit, up to 100%
de:360553763	Abyssal Monsters have increased Difficulty and Reward for each closed Pit
de:360553763	Abyssal Monsters in Map have increased Difficulty and Reward for each closed Pit
e:3979226081	Abyssal Wasting also applies #% to Cold Resistance
e:2991563371	Abyssal Wasting also applies #% to Fire Resistance
e:1726353460	Abyssal Wasting also applies #% to Lightning Resistance
e:3134931479	Abyssal Wasting you inflict also gives targets 10% chance to explode on death, dealing a tenth of their life as Physical Damage
e:1986082444	Abyssal Wasting you inflict also prevents targets from dealing Critical Hits
e:4149923257	Abyssal Wasting you inflict also prevents targets from inflicting Elemental Ailments
e:1679776108	Abyssal Wasting you inflict has Infinite Duration
e:2722831300	Abysses in Area have #% increased chance to lead to an Abyssal Depths
e:2722831300	Abysses in Map have #% increased chance to lead to an Abyssal Depths
de:944630113	Abysses in Map spawn #% increased Monsters
de:2399592398	Abysses lead to an Abyssal Boss
de:2278777540	Abysses lead to an Abyssal Depths
de:944630113	Abysses spawn #% increased Monsters
e:2161347476	Accuracy Rating is Doubled
e:356428267	Adapt to the highest Elemental Damage Type of each Hit you take
def:3248607513	Add #% of maximum Energy Shield to your Ailment Threshold
defr:3102607795	Add #% of maximum Energy Shield to your Stun Threshold
e:674553446	Adds # to # Chaos Damage to Attacks
cdefnr:2223678961	Adds # to # Chaos damage
cdefnr:1037193709	Adds # to # Cold Damage
r:3734640451	Adds # to # Cold Damage against Chilled Enemies
def:4067062424	Adds # to # Cold damage to Attacks
cdefnr:709508406	Adds # to # Fire Damage
r:627339348	Adds # to # Fire Damage to Attacks against Ignited Enemies
defir:1573130764	Adds # to # Fire damage to Attacks
cdefnr:3336890334	Adds # to # Lightning Damage
r:90012347	Adds # to # Lightning Damage against Shocked Enemies
e:3111921451	Adds # to # Lightning Damage to Attacks per 20 Intelligence
e:3835522656	Adds # to # Lightning Damage to Unarmed Melee Hits
defi:1754445556	Adds # to # Lightning damage to Attacks
cdefr:1940865751	Adds # to # Physical Damage
defir:3032590688	Adds # to # Physical Damage to Attacks
i:2369421690	Adds Abysses to a Map # use remaining
i:4041853756	Adds Irradiated to a Map # use remaining
i:3166002380	Adds Ritual Altars to a Map # use remaining
i:3035440454	Adds Vaal Beacons to a Map # use remaining
i:1714888636	Adds a Kalguuran Expedition to a Map # use remaining
i:3879011313	Adds a Mirror of Delirium to a Map # use remaining
i:2219129443	Adds an Otherworldy Breach to a Map # use remaining
er:4185805262	After spending 200 mana your next Plant skill will be Overgrown
e:2287006936	Aftershocks of Slam skills have #% chance to create Jagged Ground
e:874646180	Aggravate Bleeding on Enemies when they Enter your Presence
e:77150784	Aggravate Bleeding on targets you Freeze
e:2312741059	Aggravating any Bleeding with this Weapon also Aggravates all Ignites on the target
i:815981827	Aimed Shot
e:1952324525	All Attacks count as Empowered Attacks
e:2314406354	All Damage dealt by Minions Contributes to Freeze Buildup
e:4012215578	All Damage from Hits Contributes to Poison Magnitude
e:1717295693	All Damage from Hits against Bleeding targets Contributes to Chill Magnitude
e:1375667591	All Damage from Hits against Poisoned targets Contributes to Chill Magnitude
e:2156230257	All Damage from Hits with this Weapon Contributes to Chill Magnitude
e:3761294489	All Damage from Hits with this Weapon Contributes to Freeze Buildup
e:4142786792	All Damage from Hits with this Weapon Contributes to Pin Buildup
e:1705072014	All Damage taken from Hits Contributes to Magnitude of Chill inflicted on you
e:2420248029	All Damage taken from Hits while Bleeding Contributes to Magnitude of Chill on you
e:1291285202	All Damage taken from Hits while Poisoned Contributes to Magnitude of Chill on you
e:3874491706	All Mage's Legacies have #% increased effect per duplicate Mage's Legacy you have
r:3814102597	All damage taken bypasses Runic Ward
er:1910743684	All damage with this Weapon causes Electrocution buildup
e:4258251165	Allies in your Presence Gain #% of Damage as Extra Chaos Damage
e:2173791158	Allies in your Presence Gain #% of Damage as Extra Fire Damage
defr:4010677958	Allies in your Presence Regenerate # Life per second
ef:678416802	Allies in your Presence Regenerate # Rage per second if you have gained Rage Recently
e:3081479811	Allies in your Presence Regenerate #% of their Maximum Life per second
r:1911097163	Allies in your Presence Regenerate #% of your Maximum Life per second
er:839061788	Allies in your Presence Regenerate Life equal to #% of your maximum Life per second
er:420762674	Allies in your Presence Regenerate Mana equal to #% of your maximum Mana per second
der:262946222	Allies in your Presence deal # to # added Attack Chaos Damage
def:2347036682	Allies in your Presence deal # to # added Attack Cold Damage
def:849987426	Allies in your Presence deal # to # added Attack Fire Damage
defr:2854751904	Allies in your Presence deal # to # added Attack Lightning Damage
defr:1574590649	Allies in your Presence deal # to # added Attack Physical Damage
cdefnr:1798257884	Allies in your Presence deal #% increased Damage
e:1004313259	Allies in your Presence gain #% of the total Armour on your equipped Armour Items Allies in your Presence gain #% of the total Evasion on your equipped Armour Items
e:3868419741	Allies in your Presence gain added Attack Damage equal to #% of your main hand Weapon's damage
ef:3169585282	Allies in your Presence have # to Accuracy Rating
defnr:1998951374	Allies in your Presence have #% increased Attack Speed
defnr:289128254	Allies in your Presence have #% increased Cast Speed
defnr:3057012405	Allies in your Presence have #% increased Critical Damage Bonus
defr:1250712710	Allies in your Presence have #% increased Critical Hit Chance
r:632743438	Allies in your Presence have #% increased Movement Speed
defr:3850614073	Allies in your Presence have #% to all Elemental Resistances
e:1361645249	Allies in your Presence have Block Chance equal to yours
r:3329501096	Allies in your Presence share Charges with you
e:3929993388	Allocates # Sinister Jewel sockets
cen:2954116742|47569	Allocates A Debt to Darkness
cen:2954116742|16330	Allocates A Thirst for More
cefn:2954116742|7338	Allocates Abasement
cefn:2954116742|43082	Allocates Acceleration
cefn:2954116742|12822	Allocates Adaptable Assault
cefn:2954116742|43250	Allocates Adaptive Skin
cefn:2954116742|35876	Allocates Admonisher
cefn:2954116742|17340	Allocates Adrenaline Rush
cefn:2954116742|43829	Allocates Advanced Munitions
cen:2954116742|4295	Allocates Adverse Growth
cefn:2954116742|4716	Allocates Afterimage
cen:2954116742|50253	Allocates Aftershocks
cen:2954116742|59938	Allocates Against the Elements
cefn:2954116742|6655	Allocates Aggravation
cefn:2954116742|8896	Allocates Agile Sprinter
cefn:2954116742|56493	Allocates Agile Succession
cefn:2954116742|43088	Allocates Agonising Calamity
cen:2954116742|55817	Allocates Alchemical Oil
cen:2954116742|43854	Allocates All For One
cefn:2954116742|58016	Allocates All Natural
cen:2954116742|48974	Allocates Altered Brain Chemistry
cefn:2954116742|23764	Allocates Alternating Current
cefn:2954116742|20558	Allocates Among the Hordes
cefn:2954116742|2575	Allocates Ancestral Alacrity
cen:2954116742|26339	Allocates Ancestral Artifice
n:2954116742|6681	Allocates Ancestral Blockade
n:2954116742|27049	Allocates Ancestral Boon
cefn:2954116742|5728	Allocates Ancient Aegis
cen:2954116742|62431	Allocates Anticipation
cefn:2954116742|38398	Allocates Apocalypse
cen:2954116742|2226	Allocates Apostle of Decay
cefn:2954116742|46224	Allocates Arcane Alchemy
cefn:2954116742|14324	Allocates Arcane Blossom
cefn:2954116742|19044	Allocates Arcane Intensity
cefn:2954116742|46972	Allocates Arcane Mixtures
cefn:2954116742|16940	Allocates Arcane Nature
cefn:2954116742|46124	Allocates Arcane Remnants
cen:2954116742|26926	Allocates Archon of Undeath
cefn:2954116742|42045	Allocates Archon of the Blizzard
cefn:2954116742|27434	Allocates Archon of the Storm
cefn:2954116742|49088	Allocates Armed Force
cefn:2954116742|51820	Allocates Arohongui's Crescent
cen:2954116742|12245	Allocates Arsonist
cen:2954116742|58817	Allocates Artillery Strike
cefn:2954116742|12661	Allocates Asceticism
cefn:2954116742|27388	Allocates Aspiring Genius
cefn:2954116742|35560	Allocates At your Command
cefn:2954116742|17696	Allocates Augmented Flesh
cefn:2954116742|20397	Allocates Authority
cen:2954116742|28272	Allocates Autumn Forest
cen:2954116742|31356	Allocates Avalanche
cefn:2954116742|50673	Allocates Avoiding Deflection
cefn:2954116742|33059	Allocates Back in Action
cefn:2954116742|53853	Allocates Backup Plan
cen:2954116742|62455	Allocates Bannerman
cefn:2954116742|50562	Allocates Barbaric Strength
cefn:2954116742|22817	Allocates Barbed Head
cefn:2954116742|50062	Allocates Barrier of Venarius
cen:2954116742|8916	Allocates Bashing Beast
cen:2954116742|37846	Allocates Bastion of Light
cen:2954116742|3608	Allocates Battle Dance
cefn:2954116742|64240	Allocates Battle Fever
cefn:2954116742|37276	Allocates Battle Trance
cen:2954116742|41620	Allocates Bear's Roar
cefn:2954116742|59720	Allocates Beastial Skin
cefn:2954116742|25482	Allocates Beef
cefn:2954116742|5642	Allocates Behemoth
cefn:2954116742|10873	Allocates Bestial Rage
cen:2954116742|15825	Allocates Bhatair's Storm
cen:2954116742|38329	Allocates Biting Frost
n:2954116742|143	Allocates Blackfire Brew
n:2954116742|21816	Allocates Blade Capacitor
cefn:2954116742|17029	Allocates Blade Catcher
cefn:2954116742|2394	Allocates Blade Flurry
cen:2954116742|49770	Allocates Blade Transistor
n:2954116742|53237	Allocates Bladekeeper
n:2954116742|32979	Allocates Blademaster
cen:2954116742|25753	Allocates Blazing Arms
cefn:2954116742|18308	Allocates Bleeding Out
cen:2954116742|48925	Allocates Blessing of the Moon
cen:2954116742|57538	Allocates Blighted Barbs
cen:2954116742|4423	Allocates Blighted Blade
cefn:2954116742|20916	Allocates Blinding Strike
cen:2954116742|52684	Allocates Blistering Sandstorm
cefn:2954116742|39083	Allocates Blood Rush
cefn:2954116742|48524	Allocates Blood Transfusion
cefn:2954116742|35792	Allocates Blood of Rage
cen:2954116742|49214	Allocates Blood of the Wolf
cefn:2954116742|54990	Allocates Bloodletting
cen:2954116742|10772	Allocates Bloodthirsty
cefn:2954116742|42177	Allocates Blurred Motion
cefn:2954116742|26070	Allocates Bolstering Yell
cen:2954116742|712	Allocates Bond of the Ape
cefn:2954116742|1448	Allocates Bond of the Cat
cefn:2954116742|47853	Allocates Bond of the Mamba
cefn:2954116742|52568	Allocates Bond of the Owl
cen:2954116742|34478	Allocates Bond of the Viper
cefn:2954116742|5191	Allocates Bond of the Wolf
cefn:2954116742|33229	Allocates Bone Armour
cen:2954116742|26563	Allocates Bone Spike
cefn:2954116742|52618	Allocates Boon of the Beast
cefn:2954116742|15114	Allocates Boundless Growth
cefn:2954116742|23244	Allocates Bounty Hunter
cen:2954116742|24721	Allocates Brain Freeze
cefn:2954116742|50498	Allocates Brain Storm
cefn:2954116742|37806	Allocates Branching Bolts
cen:2954116742|14777	Allocates Bravado
cefn:2954116742|21453	Allocates Breakage
cefn:2954116742|39347	Allocates Breaking Blows
cefn:2954116742|7777	Allocates Breaking Point
cefn:2954116742|24655	Allocates Breath of Fire
cefn:2954116742|18086	Allocates Breath of Ice
cefn:2954116742|61338	Allocates Breath of Lightning
cefn:2954116742|9535	Allocates Brinerot Ferocity
cefn:2954116742|48565	Allocates Bringer of Order
cefn:2954116742|53935	Allocates Briny Carapace
cen:2954116742|17600	Allocates Brother in Arms
cen:2954116742|63541	Allocates Brush Off
cefn:2954116742|50392	Allocates Brute Strength
cefn:2954116742|15986	Allocates Building Toxins
cefn:2954116742|53294	Allocates Burn Away
cefn:2954116742|8554	Allocates Burning Nature
cefn:2954116742|6544	Allocates Burning Strikes
cen:2954116742|35324	Allocates Burnout
cen:2954116742|6514	Allocates Cacophony
cen:2954116742|32799	Allocates Captivating Companionship
cefn:2954116742|50795	Allocates Careful Aim
cefn:2954116742|17955	Allocates Careful Consideration
cen:2954116742|47994	Allocates Careful Planning
cefn:2954116742|44005	Allocates Casting Cascade
cen:2954116742|54603	Allocates Cataclysm
cefn:2954116742|31433	Allocates Catalysis
n:2954116742|29726	Allocates Catalytic Trigger
cefn:2954116742|9472	Allocates Catapult
cen:2954116742|54425	Allocates Celestial Concoction
cefn:2954116742|32664	Allocates Chakra of Breathing
cefn:2954116742|63400	Allocates Chakra of Elements
cefn:2954116742|25362	Allocates Chakra of Impact
cefn:2954116742|35031	Allocates Chakra of Life
cefn:2954116742|28963	Allocates Chakra of Rhythm
cefn:2954116742|42347	Allocates Chakra of Sight
cen:2954116742|42760	Allocates Chakra of Stability
cefn:2954116742|29306	Allocates Chakra of Thought
cen:2954116742|43370	Allocates Champion of Sarn
n:2954116742|23537	Allocates Champion of Theopolis
cefn:2954116742|5410	Allocates Channelled Heritage
cefn:2954116742|23427	Allocates Chilled to the Bone
cefn:2954116742|5686	Allocates Chillproof
cefn:2954116742|39990	Allocates Chronomancy
cefn:2954116742|21213	Allocates Cirel of Tarth's Light
cen:2954116742|1466	Allocates Clawed Hammer
cefn:2954116742|63659	Allocates Clever Construction
cefn:2954116742|4627	Allocates Climate Change
cefn:2954116742|38479	Allocates Close Confines
cefn:2954116742|29514	Allocates Cluster Bombs
cen:2954116742|9290	Allocates Coagulation
cefn:2954116742|44330	Allocates Coated Arms
cefn:2954116742|35618	Allocates Cold Coat
cefn:2954116742|26518	Allocates Cold Nature
cefn:2954116742|45751	Allocates Colossal Shield
cefn:2954116742|47363	Allocates Colossal Weapon
cefn:2954116742|24753	Allocates Combat Prowess
cefn:2954116742|28044	Allocates Coming Calamity
cefn:2954116742|42660	Allocates Commanding Rage
cen:2954116742|34617	Allocates Conall the Hunted
cefn:2954116742|36931	Allocates Concussive Attack
cen:2954116742|52257	Allocates Conductive Embrace
n:2954116742|32094	Allocates Congelation
cen:2954116742|35356	Allocates Conjurer's Catalyst
n:2954116742|15740	Allocates Conjurer's Cocktail
cefn:2954116742|34300	Allocates Conservative Casting
cefn:2954116742|15030	Allocates Consistent Intake
cefn:2954116742|54640	Allocates Constricting
cefn:2954116742|36623	Allocates Convalescence
cefn:2954116742|56776	Allocates Cooked
cefn:2954116742|6133	Allocates Core of the Guardian
cen:2954116742|27761	Allocates Counterstancing
cefn:2954116742|50687	Allocates Coursing Energy
cen:2954116742|63451	Allocates Cranial Impact
cefn:2954116742|9323	Allocates Craving Slaughter
cen:2954116742|20511	Allocates Cremating Cries
cefn:2954116742|19715	Allocates Cremation
cefn:2954116742|43677	Allocates Crippling Toxins
cefn:2954116742|45488	Allocates Cross Strike
cefn:2954116742|42981	Allocates Cruel Methods
cefn:2954116742|7668	Allocates Crushing Fear
cefn:2954116742|35739	Allocates Crushing Judgement
cefn:2954116742|18505	Allocates Crushing Verdict
cen:2954116742|7706	Allocates Crypt Acolyte
cefn:2954116742|4810	Allocates Crypt Keeper
cefn:2954116742|38895	Allocates Crystal Elixir
cefn:2954116742|61026	Allocates Crystalline Flesh
cefn:2954116742|32151	Allocates Crystalline Resistance
cefn:2954116742|5332	Allocates Crystallised Immunities
cefn:2954116742|36341	Allocates Cull the Hordes
cen:2954116742|13708	Allocates Curved Weapon
cefn:2954116742|32507	Allocates Cut to the Bone
cen:2954116742|64326	Allocates Danger Close
cen:2954116742|7128	Allocates Dangerous Blossom
cefn:2954116742|63074	Allocates Dark Entries
cen:2954116742|20495	Allocates Dark Entropy
cefn:2954116742|30523	Allocates Dead can Dance
cefn:2954116742|49618	Allocates Deadly Flourish
cefn:2954116742|29288	Allocates Deadly Invocations
cefn:2954116742|38053	Allocates Deafening Cries
cefn:2954116742|8904	Allocates Death from Afar
n:2954116742|19206	Allocates Deceptive Coin
cefn:2954116742|17664	Allocates Decisive Retreat
cen:2954116742|5594	Allocates Decrepifying Curse
cen:2954116742|4914	Allocates Deep Chalice
cen:2954116742|16142	Allocates Deep Freeze
cefn:2954116742|40166	Allocates Deep Trance
cefn:2954116742|45612	Allocates Defensive Reflexes
cefn:2954116742|10681	Allocates Defensive Stance
cefn:2954116742|32354	Allocates Defiance
cen:2954116742|24387	Allocates Dekhara Swiftness
cen:2954116742|45329	Allocates Delayed Danger
cefn:2954116742|38570	Allocates Demolitionist
cefn:2954116742|4931	Allocates Dependable Ward
cefn:2954116742|28267	Allocates Desensitisation
cen:2954116742|37967	Allocates Desert's Scorn
cefn:2954116742|56616	Allocates Desperate Times
n:2954116742|40926	Allocates Despoliation
cefn:2954116742|14343	Allocates Deterioration
en:2954116742|37688	Allocates Devastating Devices
cefn:2954116742|48006 n:2954116742|1155	Allocates Devastation
cefn:2954116742|2344	Allocates Dimensional Weakspot
cefn:2954116742|24483	Allocates Direct Approach
cen:2954116742|44573	Allocates Disciplined Training
cefn:2954116742|38459	Allocates Disorientation
cefn:2954116742|58939	Allocates Dispatch Foes
cen:2954116742|5207	Allocates Dissimulation
cefn:2954116742|52245	Allocates Distant Dreamer
cen:2954116742|4544	Allocates Distilled Power
cefn:2954116742|32721	Allocates Distracted Target
cefn:2954116742|47514	Allocates Dizzying Hits
cen:2954116742|1420	Allocates Dizzying Sweep
cefn:2954116742|26214	Allocates Dominion
cen:2954116742|58894	Allocates Dominus' Providence
cefn:2954116742|57190	Allocates Doomsayer
cen:2954116742|1502	Allocates Draiocht Cleansing
cen:2954116742|32858	Allocates Dread Engineer's Concoction
cefn:2954116742|11838	Allocates Dreamcatcher
cefn:2954116742|40073	Allocates Drenched
cefn:2954116742|3688	Allocates Dynamism
cefn:2954116742|10315	Allocates Easy Going
cen:2954116742|64525	Allocates Easy Target
cefn:2954116742|60692	Allocates Echoing Flames
cefn:2954116742|5257	Allocates Echoing Frost
cefn:2954116742|7302	Allocates Echoing Pulse
cefn:2954116742|5703	Allocates Echoing Thunder
cefn:2954116742|33093	Allocates Effervescent
cefn:2954116742|46692	Allocates Efficient Alchemy
cefn:2954116742|16790	Allocates Efficient Casting
cefn:2954116742|30408	Allocates Efficient Contraptions
cefn:2954116742|42245	Allocates Efficient Inscriptions
cefn:2954116742|94	Allocates Efficient Killing
cen:2954116742|53683	Allocates Efficient Loading
cefn:2954116742|3894	Allocates Eldritch Will
cefn:2954116742|55708	Allocates Electric Amplification
cen:2954116742|56988	Allocates Electric Blood
cefn:2954116742|30546	Allocates Electrified Claw
cen:2954116742|56767	Allocates Electrifying Daze
cefn:2954116742|26291	Allocates Electrifying Nature
cefn:2954116742|7275	Allocates Electrocuting Exposure
cefn:2954116742|36364	Allocates Electrocution
cefn:2954116742|43090	Allocates Electrotherapy
cen:2954116742|59781	Allocates Embodiment of Death
cefn:2954116742|10612	Allocates Embodiment of Frost
cefn:2954116742|15991	Allocates Embodiment of Lightning
cefn:2954116742|43423	Allocates Emboldened Avatar
cen:2954116742|10727	Allocates Emboldening Casts
cen:2954116742|34553	Allocates Emboldening Lead
cefn:2954116742|9928	Allocates Embracing Frost
cen:2954116742|23685	Allocates Emergency Cork
cen:2954116742|8782	Allocates Empowering Infusions
cefn:2954116742|8397	Allocates Empowering Remains
cefn:2954116742|40985	Allocates Empowering Remnants
cen:2954116742|7542	Allocates Encompassing Domain
cefn:2954116742|19955	Allocates Endless Blizzard
cefn:2954116742|8273	Allocates Endless Circuit
cen:2954116742|62210	Allocates Endless Dance
cefn:2954116742|5663	Allocates Endurance
cefn:2954116742|15443	Allocates Endured Suffering
cefn:2954116742|59070	Allocates Enduring Archon
cen:2954116742|42103	Allocates Enduring Deflection
cefn:2954116742|40399	Allocates Energise
cefn:2954116742|43633	Allocates Energising Archon
cen:2954116742|34541	Allocates Energising Deflection
cefn:2954116742|2814	Allocates Engineered Blaze
cen:2954116742|53287	Allocates Engineering Enigma
cefn:2954116742|44299	Allocates Enhanced Barrier
cefn:2954116742|51707	Allocates Enhanced Reflexes
cen:2954116742|56237	Allocates Enhancing Attacks
cefn:2954116742|30720	Allocates Entropic Incarnation
cefn:2954116742|65243	Allocates Enveloping Presence
cefn:2954116742|61404	Allocates Equilibrium
cefn:2954116742|20032	Allocates Erraticism
cen:2954116742|42032	Allocates Escalating Mayhem
cefn:2954116742|38628	Allocates Escalating Toxins
cen:2954116742|9187	Allocates Escalation
cefn:2954116742|5227	Allocates Escape Strategy
cefn:2954116742|17854	Allocates Escape Velocity
cefn:2954116742|42077	Allocates Essence Infusion
cen:2954116742|2967	Allocates Eternal Agony
cefn:2954116742|16256	Allocates Ether Flow
cefn:2954116742|52191	Allocates Event Horizon
cen:2954116742|13524	Allocates Everlasting Glory
cefn:2954116742|24087	Allocates Everlasting Infusions
cefn:2954116742|41753	Allocates Evocational Practitioner
n:2954116742|52977	Allocates Excruciation
cefn:2954116742|47420	Allocates Expendable Army
cefn:2954116742|39050	Allocates Exploit
cefn:2954116742|48581	Allocates Exploit the Elements
cefn:2954116742|36333	Allocates Explosive Empowerment
cefn:2954116742|21206	Allocates Explosive Impact
cen:2954116742|27417	Allocates Explosives Expert
cen:2954116742|55835	Allocates Exposed to the Cosmos
cefn:2954116742|10423	Allocates Exposed to the Inferno
cefn:2954116742|40990	Allocates Exposed to the Storm
cefn:2954116742|56112	Allocates Extinguishing Exhalation
cen:2954116742|44914	Allocates Eye for Trouble
cefn:2954116742|31172	Allocates Falcon Technique
cefn:2954116742|60464	Allocates Fan the Flames
cefn:2954116742|35477	Allocates Far Sighted
cefn:2954116742|55	Allocates Fast Acting Toxins
cefn:2954116742|3921	Allocates Fate Finding
cefn:2954116742|59214	Allocates Fated End
cefn:2954116742|19546	Allocates Favourable Odds
cen:2954116742|22532	Allocates Fearful Paralysis
cefn:2954116742|60764	Allocates Feathered Fletching
cefn:2954116742|9968	Allocates Feel the Earth
cefn:2954116742|21537	Allocates Fervour
n:2954116742|41601	Allocates Festering Wounds
cefn:2954116742|2999	Allocates Final Barrage
cefn:2954116742|51867	Allocates Finality
cefn:2954116742|38969	Allocates Finesse
cefn:2954116742|29899	Allocates Finish Them
cefn:2954116742|61601	Allocates Finish the Job
cefn:2954116742|54911	Allocates Firestarter
cefn:2954116742|29527	Allocates First Approach
cefn:2954116742|49356	Allocates First Principle of the Hollow
cen:2954116742|59657	Allocates First Teachings of the Keeper
cen:2954116742|52669	Allocates Flamekeeper
cefn:2954116742|62963	Allocates Flamewalker
cen:2954116742|43584	Allocates Flare
cefn:2954116742|12337	Allocates Flash Storm
cefn:2954116742|64851	Allocates Flashy Parrying
cefn:2954116742|21164	Allocates Fleshcrafting
cen:2954116742|4985	Allocates Flip the Script
cen:2954116742|59438	Allocates Flow of Life
cen:2954116742|32128	Allocates Flow of Time
cefn:2954116742|33852	Allocates Flurry
cen:2954116742|33730	Allocates Focused Channel
cefn:2954116742|9227	Allocates Focused Thrust
n:2954116742|44424	Allocates For Battle
n:2954116742|47490	Allocates For Honour
cen:2954116742|16981	Allocates For Justice
cen:2954116742|5780	Allocates Forager
cefn:2954116742|3985	Allocates Forces of Nature
cefn:2954116742|48103	Allocates Forcewave
cen:2954116742|55568	Allocates Forthcoming
cefn:2954116742|23940	Allocates Fortified Aegis
n:2954116742|29875	Allocates Fortified Flask
cen:2954116742|53607	Allocates Fortified Location
cefn:2954116742|35855	Allocates Fortifying Blood
cefn:2954116742|59208	Allocates Frantic Fighter
cen:2954116742|39911	Allocates Frantic Reach
cefn:2954116742|28441	Allocates Frantic Swings
cefn:2954116742|32301	Allocates Frazzled
cefn:2954116742|51606	Allocates Freedom of Movement
cefn:2954116742|40270	Allocates Frenetic
cefn:2954116742|48699	Allocates Frostwalker
cen:2954116742|20289	Allocates Frozen Claw
cefn:2954116742|50715	Allocates Frozen Limit
cefn:2954116742|14383	Allocates Fuel the Fight
cen:2954116742|20827	Allocates Full Counter
cefn:2954116742|37543	Allocates Full Recovery
cefn:2954116742|33887	Allocates Full Salvo
cefn:2954116742|24630	Allocates Fulmination
cefn:2954116742|17725	Allocates Gelid Fangs
cefn:2954116742|32976	Allocates Gem Enthusiast
cefn:2954116742|27875	Allocates General Electric
cefn:2954116742|17150	Allocates General's Bindings
cen:2954116742|26278	Allocates Giants Bellow
cefn:2954116742|9020	Allocates Giantslayer
cefn:2954116742|46365	Allocates Gigantic Following
cen:2954116742|11645	Allocates Glaciated
cefn:2954116742|41972	Allocates Glaciation
cefn:2954116742|56488	Allocates Glancing Deflection
cefn:2954116742|23939	Allocates Glazed Flesh
cen:2954116742|63031	Allocates Glorious Anticipation
cefn:2954116742|47316	Allocates Goring
cefn:2954116742|27704	Allocates Grace of the Ancestors
cen:2954116742|14865	Allocates Grandstanding
cefn:2954116742|41905	Allocates Gravedigger
cen:2954116742|27687	Allocates Greatest Defence
cen:2954116742|10048	Allocates Greatsword
cefn:2954116742|58714	Allocates Grenadier
cefn:2954116742|31175	Allocates Grip of Evil
cefn:2954116742|20416	Allocates Grit
n:2954116742|56959	Allocates Groundbreaking
cen:2954116742|19195	Allocates Grounded Chalice
cefn:2954116742|13844	Allocates Growing Peril
cefn:2954116742|14945	Allocates Growing Swarm
cefn:2954116742|4331	Allocates Guided Hand
cefn:2954116742|46499	Allocates Guts
cefn:2954116742|29762	Allocates Guttural Roar
cefn:2954116742|44974	Allocates Hail
cefn:2954116742|15374	Allocates Hale Heart
cen:2954116742|52803	Allocates Hale Traveller
cefn:2954116742|34531	Allocates Hallowed
cefn:2954116742|40480	Allocates Harmonic Generator
n:2954116742|16395	Allocates Harmony of Elements
cefn:2954116742|12611	Allocates Harness the Elements
cen:2954116742|26331	Allocates Harsh Winter
cefn:2954116742|44293	Allocates Hastening Barrier
cefn:2954116742|48215	Allocates Headshot
cefn:2954116742|35966	Allocates Heart Tissue
cen:2954116742|16820	Allocates Heart of the Brave
cen:2954116742|9896	Allocates Heartstopping Presence
cefn:2954116742|372	Allocates Heatproof
cefn:2954116742|11826	Allocates Heavy Ammunition
cen:2954116742|59589	Allocates Heavy Armour
cefn:2954116742|27290	Allocates Heavy Blade
cefn:2954116742|27491	Allocates Heavy Buffer
cefn:2954116742|56997	Allocates Heavy Contact
cefn:2954116742|15617	Allocates Heavy Drinker
cefn:2954116742|4959	Allocates Heavy Frost
cefn:2954116742|41512	Allocates Heavy Weaponry
cefn:2954116742|48418	Allocates Hefty Unit
cen:2954116742|14258	Allocates Hidden Hand
cen:2954116742|41935	Allocates Hide of the Bear
cefn:2954116742|30456	Allocates High Alert
cen:2954116742|54805	Allocates Hindered Capabilities
cen:2954116742|60273	Allocates Hindering Obstacles
cen:2954116742|23935	Allocates Hinekora's Fury
n:2954116742|5660	Allocates Hinekora's Protection
cefn:2954116742|28329	Allocates Hoarfrost
cen:2954116742|23078	Allocates Holy Protector
cefn:2954116742|53150	Allocates Honed Blade
cefn:2954116742|48014	Allocates Honourless
cefn:2954116742|4673	Allocates Hulking Smash
cefn:2954116742|57471	Allocates Hunker Down
cefn:2954116742|48617	Allocates Hunter
cen:2954116742|33099	Allocates Hunter's Talisman
cen:2954116742|32655	Allocates Hunting Companion
cen:2954116742|23907	Allocates Ice Storm
cefn:2954116742|55847	Allocates Ice Walls
cefn:2954116742|4031	Allocates Icebreaker
cefn:2954116742|32932	Allocates Ichlotl's Inferno
cefn:2954116742|7341	Allocates Ignore Pain
cen:2954116742|51105	Allocates Ikiaho's Teachings
cefn:2954116742|1823	Allocates Illuminated Crown
cefn:2954116742|50912	Allocates Imbibed Power
cefn:2954116742|19156	Allocates Immaterial
cefn:2954116742|53030	Allocates Immolation
cefn:2954116742|24062	Allocates Immortal Infamy
cefn:2954116742|51871	Allocates Immortal Thirst
cefn:2954116742|16626	Allocates Impact Area
cefn:2954116742|64443	Allocates Impact Force
cefn:2954116742|46696	Allocates Impair
cefn:2954116742|21748	Allocates Impending Doom
cefn:2954116742|65023	Allocates Impenetrable Shell
cefn:2954116742|57379	Allocates In Your Face
cefn:2954116742|35028	Allocates In the Thick of It
cefn:2954116742|62310	Allocates Incendiary
cefn:2954116742|47270	Allocates Inescapable Cold
cefn:2954116742|61354	Allocates Infernal Limit
cen:2954116742|64037	Allocates Infinite Incantation
cefn:2954116742|36085	Allocates Infused Edge
cen:2954116742|57110	Allocates Infused Flesh
cefn:2954116742|38965	Allocates Infused Limits
cefn:2954116742|24764	Allocates Infusing Power
cefn:2954116742|59387	Allocates Infusion of Power
cefn:2954116742|39567	Allocates Ingenuity
cen:2954116742|46683	Allocates Inherited Strength
cefn:2954116742|23227	Allocates Initiative
cefn:2954116742|30562	Allocates Inner Faith
cefn:2954116742|116	Allocates Insightfulness
cefn:2954116742|16150	Allocates Inspiring Ally
cefn:2954116742|4661	Allocates Inspiring Leader
n:2954116742|33755	Allocates Instilled Venom
cefn:2954116742|9736	Allocates Insulated Treads
cen:2954116742|48649	Allocates Insulating Hide
cen:2954116742|46182	Allocates Intense Dose
cefn:2954116742|65016	Allocates Intense Flames
cefn:2954116742|35369	Allocates Investing Energies
cefn:2954116742|41394	Allocates Invigorating Archon
cen:2954116742|28408	Allocates Invigorating Hate
cefn:2954116742|24491	Allocates Invocated Echoes
cefn:2954116742|51934	Allocates Invocated Efficiency
cen:2954116742|338	Allocates Invocated Limit
cen:2954116742|31724	Allocates Iron Slippers
cefn:2954116742|22626	Allocates Irreparable
cefn:2954116742|16618	Allocates Jack of all Trades
cefn:2954116742|10265	Allocates Javelin
cen:2954116742|3663	Allocates Kaom's Blessing
cen:2954116742|60955	Allocates Kaom's Roar
cefn:2954116742|37302	Allocates Kept at Bay
cefn:2954116742|56453	Allocates Killer Instinct
cen:2954116742|5580	Allocates Kitava's Voracity
cefn:2954116742|26107	Allocates Kite Runner
cen:2954116742|24736	Allocates Knight of Chitus
cefn:2954116742|9863	Allocates Knight of Izaro
cefn:2954116742|1861	Allocates Knight of Tarcus
cefn:2954116742|2397	Allocates Last Stand
n:2954116742|63365	Allocates Lasting Anguish
cen:2954116742|64659	Allocates Lasting Boons
cefn:2954116742|58096	Allocates Lasting Incantations
cefn:2954116742|61741	Allocates Lasting Toxins
cefn:2954116742|18496	Allocates Lasting Trauma
cefn:2954116742|8607	Allocates Lavianga's Brew
cefn:2954116742|45599	Allocates Lay Siege
cefn:2954116742|40687	Allocates Lead by Example
cen:2954116742|51446	Allocates Leather Bound Gauntlets
cefn:2954116742|63431	Allocates Leeching Toxins
cefn:2954116742|19644	Allocates Left Hand of Darkness
cefn:2954116742|4091	Allocates Left Ventricle
cefn:2954116742|55375	Allocates Licking Wounds
cefn:2954116742|31129	Allocates Lifelong Friend
cefn:2954116742|55131	Allocates Light on your Feet
cefn:2954116742|13738	Allocates Lightning Quick
cefn:2954116742|44566	Allocates Lightning Rod
cen:2954116742|60878	Allocates Lightning Storm
cefn:2954116742|56063	Allocates Lingering Horror
cefn:2954116742|16499	Allocates Lingering Whispers
cefn:2954116742|62887	Allocates Living Death
cefn:2954116742|31745	Allocates Lockdown
cefn:2954116742|56999	Allocates Locked On
cen:2954116742|12964	Allocates Lone Warrior
cefn:2954116742|31826	Allocates Long Distance Relationship
cefn:2954116742|13542	Allocates Loose Flesh
cefn:2954116742|33240	Allocates Lord of Horrors
cen:2954116742|27779	Allocates Lord of the Squall
cefn:2954116742|42959	Allocates Low Tolerance
cefn:2954116742|51891	Allocates Lucidity
cefn:2954116742|59303	Allocates Lucky Rabbit Foot
n:2954116742|53835	Allocates Lunaris' Despair
cefn:2954116742|1104	Allocates Lust for Power
cefn:2954116742|27009	Allocates Lust for Sacrifice
cefn:2954116742|44952	Allocates Made to Last
cefn:2954116742|23738	Allocates Madness in the Bones
cefn:2954116742|39568	Allocates Magnum Opus
cefn:2954116742|41580	Allocates Maiming Strike
cefn:2954116742|64050	Allocates Marathon Runner
cefn:2954116742|44756	Allocates Marked Agility
cefn:2954116742|36976	Allocates Marked for Death
cefn:2954116742|63830	Allocates Marked for Sickness
cefn:2954116742|2113	Allocates Martial Artistry
cefn:2954116742|27108	Allocates Mass Hysteria
cen:2954116742|34340	Allocates Mass Rejuvenation
cefn:2954116742|30341	Allocates Master Fletching
cen:2954116742|40345	Allocates Master of Hexes
cefn:2954116742|27513	Allocates Material Solidification
cen:2954116742|11886	Allocates Mauling Stuns
cen:2954116742|25620	Allocates Meat Recycling
n:2954116742|1403	Allocates Mechanical Genius
cefn:2954116742|3215	Allocates Melding
cefn:2954116742|43939	Allocates Melting Flames
cen:2954116742|9652	Allocates Mending Deflection
cefn:2954116742|16466	Allocates Mental Alacrity
cefn:2954116742|9226	Allocates Mental Perseverance
cefn:2954116742|24120	Allocates Mental Toughness
cen:2954116742|15287	Allocates Might of the Ossuary
cen:2954116742|10500	Allocates Mighty Tower
cefn:2954116742|45632	Allocates Mind Eraser
cefn:2954116742|11392	Allocates Molten Being
cen:2954116742|51868	Allocates Molten Carapace
cen:2954116742|36100	Allocates Molten Claw
cefn:2954116742|17548	Allocates Moment of Truth
cefn:2954116742|44765	Allocates Momentum
cen:2954116742|64770	Allocates Morgana, the Storm Seer
cefn:2954116742|47560	Allocates Multi Shot
cefn:2954116742|8810	Allocates Multitasking
cen:2954116742|50239	Allocates Mutewind Agility
cen:2954116742|35046	Allocates Mystic Avalanche
cefn:2954116742|52764	Allocates Mystical Rage
cefn:2954116742|934	Allocates Natural Immunity
cefn:2954116742|53265	Allocates Nature's Bite
cefn:2954116742|4709	Allocates Near Sighted
cefn:2954116742|35581	Allocates Near at Hand
cen:2954116742|14799	Allocates Necrolyte
cen:2954116742|10499	Allocates Necromantic Ward
cen:2954116742|55982	Allocates Necrosectomy
cefn:2954116742|11376	Allocates Necrotic Touch
cefn:2954116742|59541	Allocates Necrotised Flesh
cefn:2954116742|24438	Allocates Ngamahu's Scorching
cefn:2954116742|40292	Allocates Nimble Strength
cefn:2954116742|36630	Allocates Non Lethal
cefn:2954116742|37266	Allocates Nourishing Ally
cefn:2954116742|60992	Allocates Nurturing Guardian
cefn:2954116742|20677	Allocates Oath of the Brotherhood
cefn:2954116742|42036	Allocates Off-Balancing Retort
cen:2954116742|35918	Allocates One For All
cen:2954116742|44753	Allocates One With Flame
cefn:2954116742|34316	Allocates One with the River
cefn:2954116742|9444	Allocates One with the Storm
cefn:2954116742|58183	Allocates Ossification
cefn:2954116742|52199	Allocates Overexposure
cefn:2954116742|65204	Allocates Overflowing Power
cen:2954116742|42390	Allocates Overheating Blow
cefn:2954116742|47635	Allocates Overload
cefn:2954116742|25513	Allocates Overwhelm
cefn:2954116742|57388	Allocates Overwhelming Strike
cefn:2954116742|10295	Allocates Overzealous
cen:2954116742|21784	Allocates Pack Encouragement
cefn:2954116742|20686	Allocates Paragon
cen:2954116742|24766	Allocates Paranoia
cefn:2954116742|56016	Allocates Passthrough Rounds
cefn:2954116742|62230	Allocates Patient Barrier
cen:2954116742|65256	Allocates Pefected Priming
en:2954116742|56366	Allocates Perandus Heirloom
cefn:2954116742|60404	Allocates Perfect Opportunity
cefn:2954116742|49661	Allocates Perfectly Placed Knife
cefn:2954116742|17330	Allocates Perforation
cefn:2954116742|2863	Allocates Perpetual Freeze
n:2954116742|15435	Allocates Perpetual Motion
cefn:2954116742|34308	Allocates Personal Touch
cefn:2954116742|7651	Allocates Pierce the Heart
cefn:2954116742|17260	Allocates Piercing Claw
cefn:2954116742|9421	Allocates Piercing Ice
cen:2954116742|4534	Allocates Piercing Shot
cen:2954116742|51129	Allocates Pile On
cefn:2954116742|60083	Allocates Pin and Run
cen:2954116742|4447	Allocates Pin their Motivation
cefn:2954116742|8531	Allocates Planned Departure
cefn:2954116742|38111	Allocates Pliable Flesh
cefn:2954116742|58426	Allocates Pocket Sand
cen:2954116742|27950	Allocates Polished Iron
cefn:2954116742|57047	Allocates Polymathy
cefn:2954116742|19125	Allocates Potent Incantation
cen:2954116742|28195	Allocates Potent Port
cefn:2954116742|15083	Allocates Power Conduction
cefn:2954116742|6178	Allocates Power Shots
cen:2954116742|42714	Allocates Practised Hunter
cefn:2954116742|13895	Allocates Precise Point
cefn:2954116742|19337	Allocates Precision Salvo
cefn:2954116742|21380	Allocates Preemptive Strike
cefn:2954116742|37872	Allocates Presence Present
cefn:2954116742|32951	Allocates Preservation
cefn:2954116742|45013	Allocates Press the Advantage
cefn:2954116742|9908	Allocates Price of Freedom
cefn:2954116742|32071	Allocates Primal Growth
cen:2954116742|31364	Allocates Primal Protection
cen:2954116742|28892	Allocates Primal Rage
cefn:2954116742|50884	Allocates Primal Sundering
cefn:2954116742|26356	Allocates Primed to Explode
cefn:2954116742|62034	Allocates Prism Guard
cefn:2954116742|54814	Allocates Profane Commander
cefn:2954116742|58397	Allocates Proficiency
cefn:2954116742|19236	Allocates Projectile Bulwark
cen:2954116742|45874	Allocates Proliferating Weeds
cefn:2954116742|19442	Allocates Prolonged Assault
cefn:2954116742|49550	Allocates Prolonged Fury
cen:2954116742|14559	Allocates Prospero's Due
n:2954116742|9609	Allocates Prospero's Pact
cen:2954116742|54998	Allocates Protraction
cefn:2954116742|38614	Allocates Psychic Fragmentation
cefn:2954116742|13482	Allocates Punctured Lung
cefn:2954116742|55149	Allocates Pure Chaos
cefn:2954116742|28975	Allocates Pure Power
cen:2954116742|14265	Allocates Pyromancer
cen:2954116742|33542	Allocates Quick Fingers
cefn:2954116742|48240	Allocates Quick Recovery
cefn:2954116742|42354	Allocates Quick Sand
cen:2954116742|55450	Allocates Rallying Form
cefn:2954116742|43791	Allocates Rallying Icon
cefn:2954116742|62609	Allocates Ramako's Solstice
cefn:2954116742|64119	Allocates Rapid Reload
cefn:2954116742|7604	Allocates Rapid Strike
cefn:2954116742|6229	Allocates Rapier
cefn:2954116742|62185	Allocates Rattled
cefn:2954116742|3567	Allocates Raw Mana
cefn:2954116742|17372	Allocates Reaching Strike
cefn:2954116742|8827	Allocates Readied Recovery
n:2954116742|52308	Allocates Ready to Strike
cefn:2954116742|10602	Allocates Reaving
cen:2954116742|61309	Allocates Redblade Discipline
cefn:2954116742|45244	Allocates Refills
cen:2954116742|26447	Allocates Refocus
cefn:2954116742|20388	Allocates Regenerative Flesh
cen:2954116742|56388	Allocates Reinforced Rallying
cefn:2954116742|35809	Allocates Reinvigoration
cefn:2954116742|55180	Allocates Relentless Fallen
cefn:2954116742|1506	Allocates Remnant Attraction
cefn:2954116742|65468	Allocates Repeating Explosives
cefn:2954116742|21251	Allocates Replenishing Horde
cefn:2954116742|20414	Allocates Reprisal
cefn:2954116742|10029	Allocates Repulsion
cen:2954116742|25361	Allocates Resolute Reach
cen:2954116742|56860	Allocates Resolute Reprisal
cefn:2954116742|40325	Allocates Resolution
cefn:2954116742|38972	Allocates Restless Dead
cefn:2954116742|31773	Allocates Resurging Archon
cefn:2954116742|7395	Allocates Retaliation
cen:2954116742|9009	Allocates Return to Nature
cefn:2954116742|7062	Allocates Reusable Ammunition
cefn:2954116742|3188	Allocates Revenge
cen:2954116742|33400	Allocates Reverberating Parry
cefn:2954116742|8660	Allocates Reverberation
cen:2954116742|37619	Allocates Rhythm of Fire
cen:2954116742|13693	Allocates Rhythm of Ice
cefn:2954116742|8957	Allocates Right Hand of Darkness
en:2954116742|59263	Allocates Ripping Blade
cen:2954116742|665	Allocates Rivers of Blood
cefn:2954116742|28613	Allocates Roaring Cries
cefn:2954116742|60269	Allocates Roil
cefn:2954116742|61112	Allocates Roll and Strike
n:2954116742|25823	Allocates Rongokurai's Grace
cen:2954116742|8483	Allocates Ruin
n:2954116742|35220	Allocates Ruination
cen:2954116742|18959	Allocates Ruinic Helm
cefn:2954116742|53566	Allocates Run and Gun
cefn:2954116742|14294	Allocates Sacrificial Blood
cefn:2954116742|25619	Allocates Sand in the Eyes
cefn:2954116742|58215	Allocates Sanguimantic Rituals
cen:2954116742|61197	Allocates Sanguine Rite
n:2954116742|55958	Allocates Sanguinic Corruption
cen:2954116742|42070	Allocates Saqawal's Guidance
cen:2954116742|35743	Allocates Saqawal's Hide
cen:2954116742|62237	Allocates Saqawal's Talon
cefn:2954116742|63255	Allocates Savagery
cefn:2954116742|18397	Allocates Savoured Blood
cefn:2954116742|45713	Allocates Savouring
cen:2954116742|60619	Allocates Scales of the Wyvern
cen:2954116742|39884	Allocates Searing Heat
cen:2954116742|52229	Allocates Secrets of the Orb
cefn:2954116742|5009	Allocates Seeing Stars
cefn:2954116742|23630	Allocates Self Immolation
cefn:2954116742|44917	Allocates Self Mortification
cefn:2954116742|13457	Allocates Shadow Dancing
cen:2954116742|57617	Allocates Shapeshifted Damage
cefn:2954116742|61703	Allocates Sharpened Claw
efn:2954116742|62001	Allocates Sharpened Storm
cefn:2954116742|41811	Allocates Shatter Palm
cen:2954116742|49740	Allocates Shattered Crystal
cefn:2954116742|48658	Allocates Shattering
cen:2954116742|53527	Allocates Shattering Blow
cen:2954116742|30395	Allocates Shattering Claws
cefn:2954116742|64415	Allocates Shattering Daze
cefn:2954116742|15644	Allocates Shedding Skin
cen:2954116742|37244	Allocates Shield Expertise
cefn:2954116742|53941	Allocates Shimmering
cefn:2954116742|5335	Allocates Shimmering Mirage
cefn:2954116742|29800	Allocates Shocking Limit
cefn:2954116742|32448	Allocates Shockproof
cen:2954116742|1087	Allocates Shockwaves
cefn:2954116742|46296	Allocates Short Shot
cen:2954116742|10201	Allocates Short Temper
cefn:2954116742|55060	Allocates Shrapnel
cefn:2954116742|5284	Allocates Shredding Force
cefn:2954116742|37742	Allocates Shuriken
cefn:2954116742|47088	Allocates Sic 'Em
cefn:2954116742|63037	Allocates Sigil of Fire
cefn:2954116742|40803	Allocates Sigil of Ice
cefn:2954116742|46024	Allocates Sigil of Lightning
cefn:2954116742|17229	Allocates Silent Guardian
cefn:2954116742|13724	Allocates Silent Steps
cefn:2954116742|52392	Allocates Singular Purpose
cefn:2954116742|15829	Allocates Siphon
cefn:2954116742|12906	Allocates Sitting Duck
cefn:2954116742|2645	Allocates Skullcrusher
cefn:2954116742|33216	Allocates Slicing Stance
cen:2954116742|55308	Allocates Sling Shots
cefn:2954116742|23362	Allocates Slippery Ice
cefn:2954116742|31326	Allocates Slow Burn
cen:2954116742|54148	Allocates Smoke Inhalation
cefn:2954116742|11526	Allocates Sniper
cen:2954116742|29530	Allocates Solaris' Wrath
cefn:2954116742|51169	Allocates Soul Bloom
cefn:2954116742|34473	Allocates Spaghettification
cen:2954116742|14602	Allocates Specialised Shots
cen:2954116742|55114	Allocates Specialty Sapper
cefn:2954116742|34324	Allocates Spectral Ward
cefn:2954116742|17254	Allocates Spell Haste
cefn:2954116742|49984	Allocates Spellblade
cen:2954116742|3698	Allocates Spike Pit
cefn:2954116742|40117	Allocates Spiked Armour
cefn:2954116742|36808	Allocates Spiked Shield
cefn:2954116742|1546	Allocates Spiral into Depression
cefn:2954116742|2138	Allocates Spiral into Insanity
cefn:2954116742|14934	Allocates Spiral into Mania
cen:2954116742|46565	Allocates Spirit of Daresso
cen:2954116742|9328	Allocates Spirit of the Bear
cen:2954116742|3348	Allocates Spirit of the Wolf
cen:2954116742|26104	Allocates Spirit of the Wyvern
cen:2954116742|7449	Allocates Splinters
cefn:2954116742|42302	Allocates Split Shot
cefn:2954116742|13980	Allocates Split the Earth
cefn:2954116742|20251	Allocates Splitting Ground
cefn:2954116742|23736	Allocates Spray and Pray
cefn:2954116742|11578	Allocates Spreading Shocks
cen:2954116742|1594	Allocates Spring Forest
cen:2954116742|50362	Allocates Spring Well
cefn:2954116742|63759	Allocates Stacking Toxins
cefn:2954116742|39881	Allocates Staggering Palm
cen:2954116742|61104	Allocates Staggering Wounds
cen:2954116742|6304	Allocates Stand Ground
cefn:2954116742|5802	Allocates Stand and Deliver
cen:2954116742|34908	Allocates Staunch Deflection
cen:2954116742|37408	Allocates Staunching
cefn:2954116742|26479	Allocates Steadfast Resolve
cen:2954116742|47441	Allocates Stigmata
cefn:2954116742|7163	Allocates Stimulants
cen:2954116742|64321	Allocates Stomped
cen:2954116742|55449	Allocates Stopping Power
cefn:2954116742|1603	Allocates Storm Driven
cefn:2954116742|61921	Allocates Storm Surge
cefn:2954116742|336	Allocates Storm Swell
cen:2954116742|22726	Allocates Storm's Rebuke
cefn:2954116742|43139	Allocates Stormbreaker
cefn:2954116742|38535	Allocates Stormcharged
cen:2954116742|47387	Allocates Stormkeeper
cefn:2954116742|13515	Allocates Stormwalker
cen:2954116742|45777	Allocates Straight Shot
cen:2954116742|63086	Allocates Strike Fast
cen:2954116742|19183 cen:2954116742|45177	Allocates Strike True
cen:2954116742|33922	Allocates Stripped Defences
n:2954116742|29274	Allocates Strong Brew
cefn:2954116742|10998	Allocates Strong Chin
cefn:2954116742|38342	Allocates Stupefy
cefn:2954116742|8791	Allocates Sturdy Ally
cefn:2954116742|60138	Allocates Stylebender
cen:2954116742|44322	Allocates Substitution
cefn:2954116742|55193	Allocates Subterfuge Mask
cefn:2954116742|30392	Allocates Succour
cefn:2954116742|10398	Allocates Sudden Escalation
cefn:2954116742|29372	Allocates Sudden Infuriation
cefn:2954116742|2511	Allocates Sundering
cen:2954116742|29881	Allocates Surging Beast
cefn:2954116742|42065	Allocates Surging Currents
cen:2954116742|19391	Allocates Sweeping Flame
cefn:2954116742|56806	Allocates Swift Blocking
cefn:2954116742|32353	Allocates Swift Claw
cefn:2954116742|56714	Allocates Swift Flight
cefn:2954116742|65265	Allocates Swift Interruption
cefn:2954116742|53367	Allocates Symbol of Defiance
cefn:2954116742|17825	Allocates Tactical Retreat
cefn:2954116742|22864	Allocates Tainted Strike
cen:2954116742|43396	Allocates Tasalio's Torrent
cefn:2954116742|40213	Allocates Taste for Blood
cen:2954116742|48774	Allocates Taut Flesh
cen:2954116742|18419	Allocates Tawhoa's Cultivation
cen:2954116742|23557	Allocates Tawhoa's Overgrowth
cen:2954116742|56156	Allocates Tempered Chalice
cen:2954116742|18157	Allocates Tempered Defences
cefn:2954116742|8831	Allocates Tempered Mind
cefn:2954116742|12412	Allocates Temporal Mastery
cefn:2954116742|25971	Allocates Tenfold Attacks
cefn:2954116742|56666	Allocates Thaumaturgic Generator
cefn:2954116742|7847	Allocates The Fabled Stag
cefn:2954116742|34543	Allocates The Frenzied Bear
cefn:2954116742|54031	Allocates The Great Boar
cefn:2954116742|48734	Allocates The Howling Primate
cefn:2954116742|28542	Allocates The Molten One's Gift
cefn:2954116742|2745	Allocates The Noble Wolf
cefn:2954116742|27176	Allocates The Power Within
cefn:2954116742|21349	Allocates The Quick Fox
cen:2954116742|45370	Allocates The Raging Ox
cefn:2954116742|52971	Allocates The Soul Meridian
cefn:2954116742|11774	Allocates The Spring Hare
cefn:2954116742|22811	Allocates The Wild Cat
cefn:2954116742|53185	Allocates The Winter Owl
cefn:2954116742|35849	Allocates Thickened Arteries
cefn:2954116742|56893	Allocates Thicket Warding
cefn:2954116742|19722	Allocates Thin Ice
cefn:2954116742|59433	Allocates Thirst for Endurance
cefn:2954116742|38532	Allocates Thirst for Power
cen:2954116742|43711	Allocates Thornhide
cefn:2954116742|25711	Allocates Thrill of Battle
cen:2954116742|15606	Allocates Thrill of the Fight
cefn:2954116742|60034	Allocates Thrill of the Hunt
cefn:2954116742|56265	Allocates Throatseeker
cen:2954116742|53600	Allocates Throne of Blades
cefn:2954116742|63585	Allocates Thunderstruck
cefn:2954116742|42813	Allocates Tides of Change
cefn:2954116742|24240	Allocates Time Manipulation
cefn:2954116742|65160	Allocates Titanic
cen:2954116742|2843	Allocates Tolerant Equipment
cen:2954116742|18357	Allocates Torturer's Thrill
cefn:2954116742|28482	Allocates Total Incineration
cen:2954116742|7782	Allocates Touch of the Grave
cefn:2954116742|27626	Allocates Touch the Arcane
cefn:2954116742|53823	Allocates Towering Shield
cen:2954116742|261	Allocates Toxic Sludge
cefn:2954116742|2134	Allocates Toxic Tolerance
cefn:2954116742|52180	Allocates Trained Deflection
cefn:2954116742|57785	Allocates Trained Turrets
cefn:2954116742|750	Allocates Tribal Fury
cefn:2954116742|23221	Allocates Trick Shot
cen:2954116742|53131	Allocates Tukohama's Brew
cen:2954116742|52348	Allocates Tukohama's Fury
cefn:2954116742|35564	Allocates Turn the Clock Back
cefn:2954116742|2335	Allocates Turn the Clock Forward
cefn:2954116742|1352	Allocates Unbending
cefn:2954116742|4579	Allocates Unbothering Cold
cefn:2954116742|64543	Allocates Unbound Forces
cefn:2954116742|13489	Allocates Unbreakable
cefn:2954116742|38888	Allocates Unerring Impact
cefn:2954116742|31189	Allocates Unexpected Finesse
cen:2954116742|10169	Allocates Unfettered
cefn:2954116742|8881	Allocates Unforgiving
cen:2954116742|32543	Allocates Unhindered
cefn:2954116742|51394	Allocates Unimpeded
cen:2954116742|20008	Allocates Unleash Fire
cefn:2954116742|4547	Allocates Unnatural Resilience
cefn:2954116742|51602	Allocates Unsight
cen:2954116742|33585	Allocates Unspoken Bond
cefn:2954116742|33978	Allocates Unstoppable Barrier
cen:2954116742|10774	Allocates Unyielding
cefn:2954116742|1169	Allocates Urgent Call
cefn:2954116742|17303	Allocates Utility Ordnance
cefn:2954116742|41033	Allocates Utmost Offering
cefn:2954116742|19249	Allocates Valako's Tempest
cefn:2954116742|12750	Allocates Vale Shelter
cen:2954116742|49467	Allocates Vampiric Embrace
n:2954116742|52880	Allocates Vampiric Transfusion
cen:2954116742|40904	Allocates Vastiri Storm
cen:2954116742|36776	Allocates Veil Beyond Death
cefn:2954116742|17762	Allocates Vengeance
cefn:2954116742|54937	Allocates Vengeful Fury
cefn:2954116742|4238	Allocates Versatile Arms
n:2954116742|6475	Allocates Vial of Blood
cefn:2954116742|65193	Allocates Viciousness
cefn:2954116742|22967	Allocates Vigilance
cen:2954116742|63739	Allocates Vigorous Remnants
cefn:2954116742|36507	Allocates Vile Mending
cen:2954116742|24344	Allocates Viridi's Will
cen:2954116742|31755	Allocates Vivisection
cefn:2954116742|31373	Allocates Vocal Empowerment
cefn:2954116742|3492	Allocates Void
cefn:2954116742|17882	Allocates Volatile Grenades
cefn:2954116742|11366	Allocates Volcanic Skin
cen:2954116742|31955	Allocates Voll's Protection
cefn:2954116742|46060	Allocates Voracious
cefn:2954116742|27303	Allocates Vulgar Methods
cefn:2954116742|25211	Allocates Waning Hindrances
cen:2954116742|31925	Allocates Warding Fetish
cefn:2954116742|47418	Allocates Warding Potions
cefn:2954116742|53187	Allocates Warlord Berserker
cefn:2954116742|14761	Allocates Warlord Leader
cefn:2954116742|12998	Allocates Warm the Heart
cen:2954116742|64650	Allocates Wary Dodging
cen:2954116742|51213	Allocates Wasting
cefn:2954116742|61444	Allocates Wasting Casts
cefn:2954116742|51509	Allocates Waters of Life
cen:2954116742|26363	Allocates Weary Traveller
cefn:2954116742|58198	Allocates Well of Power
cefn:2954116742|2021	Allocates Wellspring
cefn:2954116742|37514	Allocates Whirling Assault
cen:2954116742|21877	Allocates Whispers from the Dark
cefn:2954116742|46384	Allocates Wide Barrier
cefn:2954116742|7809	Allocates Wild Storm
cen:2954116742|44373	Allocates Wither Away
cen:2954116742|57921	Allocates Wolf's Claw
cefn:2954116742|62803	Allocates Woodland Aspect
cefn:2954116742|30132	Allocates Wrapped Quiver
cen:2954116742|35417	Allocates Wyvern's Breath
cefn:2954116742|11184	Allocates Zarokh's Gift
cen:2954116742|50485	Allocates Zone of Control
e:2676834156	Also grants # Guard
e:3686924792	Alternating every 5 seconds: #% increased Armour #% increased Evasion Rating
er:258955603	Alternating every 5 seconds: Take #% more Damage from Hits Take #% more Damage over time
ei:4126210832	Always Hits
e:2214130968	Always deals Critical Hits against Heavy Stunned Enemies
ef:2530234429	Ambushing Hits are Corrupting
e:2540310085	Ambushing Hits inflict Poison
i:435806025	Ambushing Hits with this Weapon are Corrupting
i:1964837119	Ambushing Hits with this weapon Break # Armour
i:1811733220	Ambushing Hits with this weapon have +#% chance to inflict Bleeding
i:1353356489	Ambushing Strikes are Lunaris Boosted
i:3722723498	Ammunition Skills load #% increased number of Bolts
e:2648570028 e:3831171903|1	Ancestral Bond
e:2446730294	Ancestral Boost has #% increased effect on your skills per summoned Spirit of Ngamahu
e:3248534916	Ancestrally Boosted Attacks deal #% increased Damage
e:2280697754	Apply # Critical Weakness to Enemies when Consuming a Mark on them
e:3831171903|35	Arcane Archery
der:2586152168	Archon recovery period expires #% faster
de:3490187949	Area contains # additional Abysses
e:358129101	Area contains # additional Azmeri Spirit
i:4160330571	Area contains # additional Chest Marker
de:3757259819	Area contains # additional packs of Beasts
de:3309089125	Area contains # additional packs of Bramble Monsters
de:1436812886	Area contains # additional packs of Ezomyte Monsters
de:4130878258	Area contains # additional packs of Faridun Monsters
def:2949706590	Area contains # additional packs of Iron Guards
de:3592067990	Area contains # additional packs of Plagued Monsters
de:1689473577	Area contains # additional packs of Transcended Monsters
de:240445958	Area contains # additional packs of Undead
de:4181857719	Area contains # additional packs of Vaal Monsters
i:1915989164	Area contains #% increased number of Monster Markers
i:2991413918	Area contains #% increased number of Remnants
ei:1640965354	Area contains #% increased number of Runic Monster Markers
e:2839545956	Area contains a Summoning Circle
e:1070816711	Area contains an additional Abyss
e:395808938	Area contains an additional Essence
de:1827854662	Area contains an additional Incubator Queen
e:2396719220	Area contains an additional Magic Chest
e:231864447	Area contains an additional Rare Chest
e:1468737867	Area contains an additional Shrine
e:3240183538	Area contains an additional Strongbox
e:2571125745	Area has #% chance to contain a Shrine
e:2388936716	Area has #% chance to contain a Strongbox
e:4098286334	Area has #% chance to contain an Essence
e:2890355696	Area has #% chance to contain four additional Abysses
e:3815617979	Area has #% increased chance to contain Azmeri Spirits
e:1825943485	Area has #% increased chance to contain Essences
e:1352729973	Area has #% increased chance to contain Rogue Exiles
e:689816330	Area has #% increased chance to contain Shrines
e:4279535856	Area has #% increased chance to contain Strongboxes
e:267210597	Area has #% increased chance to contain a Summoning Circle
def:349586058	Area has patches of Chilled Ground
def:133340941	Area has patches of Ignited Ground
de:3190283174	Area has patches of Mana Siphoning Ground
def:3477720557	Area has patches of Shocked Ground
e:3550168289	Area is inhabited by # additional Rogue Exile
de:2741291867	Area is overrun by the Abyssal
e:3049505189	Areas which contain Breaches have #% chance to contain an additional Breach
e:2440265466	Areas which contain Breaches have #% chance to contain three additional Breaches
e:3042527515	Areas with Map Powerful Map Bosses contain an additional Shrine
e:775597083	Areas with Powerful Map Bosses contain an additional Azmeri Spirit
e:2162684861	Areas with Powerful Map Bosses contain an additional Essence
e:3040603554	Areas with Powerful Map Bosses contain an additional Strongbox
e:713266390	Armour is increased by Uncapped Fire Resistance
e:2421436896	Arrows Fork
e:2138799639	Arrows Pierce all targets after Forking
e:3423006863	Arrows Pierce an additional Target
e:1243721142	Arrows Return if they have Pierced a target which had Fully Broken Armour
def:300723956	Attack Hits apply Incision
e:33298888	Attack Hits inflict Spectral Fire for # seconds
e:2720781168	Attack Projectiles Return if they Pierced at least # times
r:2608793552	Attacks Break Armour equal to #% of maximum Runic Ward
de:3868118796	Attacks Chain an additional time
e:1484500028	Attacks Gain #% of Damage as Extra Cold Damage
e:1049080093	Attacks Gain #% of Damage as Extra Fire Damage
e:2707870225	Attacks Gain #% of Damage as Extra Physical Damage
e:1288439911	Attacks Gain #% of Damage as extra Chaos Damage
e:261503687	Attacks Gain #% of Physical Damage as extra Chaos Damage
e:2157692677	Attacks cost an additional #% of your maximum Mana
e:755071031	Attacks gain added Physical damage equal to #% of their Life Cost
i:1510714129	Attacks have #% chance to Maim on Hit
i:2055966527	Attacks have #% chance to inflict Bleeding
e:3258071686	Attacks have Added maximum Lightning Damage equal to #% of maximum Mana
e:2723294374	Attacks have added Physical damage equal to #% of maximum Life
r:3035971497	Attacks spend #% of your maximum Runic Ward if possible to gain that much added Physical damage
e:446715255	Attacks that consume Blood-Soaked deal # to # Added Physical Damage per 10 Blood Loss on you
e:888649875	Attacks using your Weapons have Added Physical Damage equal to #% of the Accuracy Rating on the Weapon
e:3620731914	Attacks with this Weapon Gain #% of Physical damage as extra damage of each Element
de:3762412853	Attacks with this Weapon Penetrate #% Chaos Resistance
r:4064396395	Attacks with this Weapon Penetrate #% Elemental Resistances
r:3678845069	Attacks with this Weapon have #% chance to inflict Exposure
er:566086661	Attacks with this Weapon have Added Cold Damage equal to #% to #% of maximum Mana
cdefr:315791320	Aura Skills have #% increased Magnitudes
e:346029096 e:3831171903|4	Avatar of Fire
def:429143663	Banner Skills have #% increased Area of Effect
i:2729804981	Banner Skills have #% increased Aura Magnitudes
def:2720982137	Banner Skills have #% increased Duration
r:119336587	Banners also grant #% of Life Regenerated per second to affected targets
e:4149302743	Banners gain # Glory per second
er:2635559734	Base Critical Hit Chance for Attacks with Weapons is #%
e:4287372938	Bear Skills Convert #% of Physical Damage to Fire Damage
cef:335885735	Bears the Mark of the Abyssal Lord
i:3776010149	Bejewelled
e:3268291281	Bells you create are Immune to Elemental Ailments
e:4193188499	Benefits from consuming Frenzy Charges for your Skills have #% chance to be doubled
e:3597004637	Benefits granted by Archmage also apply to Attacks
e:2069349537	Benefits granted by Mana Tempest also apply to Attacks
ei:1451444093	Bifurcates Critical Hits
e:3831171903|28	Blackflame Covenant
e:881917501	Bleeding Enemies you Kill with Hits Shatter
e:1016759424	Bleeding you inflict deals Fire Damage instead of Physical Damage
ei:3828375170	Bleeding you inflict deals damage #% faster
e:841429130	Bleeding you inflict is Aggravated
e:3450276548	Blind Chilled enemies on Hit
cef:3587953142	Blind Enemies on Hit while you have a Ruby and a Sapphire socketed in your tree
e:60826109	Blind Targets when you Poison them
e:4195198267	Blocking Damage Poisons the Enemy as though dealing # Base Chaos Damage
e:2801937280 e:3831171903|5	Blood Magic
i:850366087	Bolts Pierce # additional target
e:842299438	Bolts fired by Crossbow Attacks have #% chance to not expend Ammunition if you've Reloaded Recently
r:1554054340	Bonded: # Life Regeneration per second
r:769693350	Bonded: # Maximum Life per Level
r:1386257341	Bonded: # to # Physical Thorns damage
r:2573124363	Bonded: # to Armour
r:1261474324	Bonded: # to Dexterity
r:3533065815	Bonded: # to Evasion Rating
r:243313994	Bonded: # to Level of all Attack Skills
r:4111152445	Bonded: # to Level of all Lightning Skills
r:3155261831	Bonded: # to Level of all Minion Skills
r:2339851060	Bonded: # to Maximum Endurance Charges
r:3986710072	Bonded: # to Maximum Frenzy Charges
r:921688168	Bonded: # to Maximum Power Charges
r:10502714	Bonded: # to Maximum Rage
r:3543085634	Bonded: # to Spirit
r:943343122	Bonded: # to Strength
r:827242569	Bonded: # to maximum Energy Shield
r:2280525771	Bonded: # to maximum Life
r:2926029365	Bonded: # to maximum Mana
r:1122225204	Bonded: # to maximum Runic Ward
r:451260031	Bonded: # to maximum number of Elemental Infusions
r:1457312571	Bonded: #% Surpassing chance for Slam Skills you use yourself to cause an Aftershock
r:3291917242	Bonded: #% chance for Charms you use to not consume Charges
r:2134854700	Bonded: #% chance for Damage of Enemies Hitting you to be Unlucky
r:1712188793	Bonded: #% chance to gain an additional random Charge when you gain a Charge
r:3909696841	Bonded: #% chance when collecting an Elemental Infusion to gain an additional Elemental Infusion of the same type
r:1350120957	Bonded: #% faster Curse Activation
r:1340512754	Bonded: #% increased Accuracy Rating
r:201058524	Bonded: #% increased Archon Buff duration
r:3724971246	Bonded: #% increased Area of Effect for Attacks
r:3854332662	Bonded: #% increased Area of Effect of Curses
r:51757548	Bonded: #% increased Armour and Evasion Rating when on Low Life
r:851475033	Bonded: #% increased Armour if you haven't Dodge Rolled Recently
r:3037356641	Bonded: #% increased Armour if you've consumed an Endurance Charge Recently
r:1920436470	Bonded: #% increased Armour while Shapeshifted
r:1334246621	Bonded: #% increased Arrow Speed
r:1323874481	Bonded: #% increased Attack Damage against Maimed Enemies
r:674141348	Bonded: #% increased Attack Damage while Shapeshifted
r:3414796717	Bonded: #% increased Attack Speed
r:3837226732	Bonded: #% increased Attack Speed while missing Runic Ward
r:1777925108	Bonded: #% increased Attack Speed while your Companion is in your Presence
r:96906928	Bonded: #% increased Bleeding Duration
r:678691134	Bonded: #% increased Blind Effect
r:477534953	Bonded: #% increased Block chance
r:625805922	Bonded: #% increased Block chance per 100 total Item Armour on Equipped Armour Items
r:227512798	Bonded: #% increased Chaos Damage
r:763465498	Bonded: #% increased Charm Charges gained
r:2233558630	Bonded: #% increased Cold Damage
r:232299587	Bonded: #% increased Cooldown Recovery Rate
r:4221147896	Bonded: #% increased Critical Damage Bonus
r:2651867031	Bonded: #% increased Critical Hit Chance
r:3311629379	Bonded: #% increased Critical Hit Chance while Shapeshifted
r:759088670	Bonded: #% increased Critical Hit chance with Ambushing Skills
r:2453678274	Bonded: #% increased Crossbow Reload speed
r:217649179	Bonded: #% increased Curse Magnitudes
r:3823333703	Bonded: #% increased Damage against Immobilised Enemies
r:95238288	Bonded: #% increased Damage for each type of Elemental Ailment on Enemy
r:1524834794	Bonded: #% increased Damage per 15 Strength
r:3412619569	Bonded: #% increased Damage while Shapeshifted
r:3835589934	Bonded: #% increased Damage while your Companion is in your Presence
r:1551750347	Bonded: #% increased Decay inflicted
r:2701582946	Bonded: #% increased Deflection Rating
r:2986637363	Bonded: #% increased Duration of Damaging Ailments on Enemies
r:2546200564	Bonded: #% increased Duration of Elemental Ailments on Enemies
r:768779746	Bonded: #% increased Effect of Consecrated Ground you create
r:1279298634	Bonded: #% increased Effect of Non-Damaging Ailments on you
r:4128954176	Bonded: #% increased Elemental Ailment Threshold
r:3037261703	Bonded: #% increased Elemental Damage
r:4224773381	Bonded: #% increased Endurance Charge Duration
r:4129869957	Bonded: #% increased Endurance, Frenzy and Power Charge Duration
r:2863421619	Bonded: #% increased Energy Shield Recharge Rate
r:2855182251	Bonded: #% increased Evasion Rating
r:2959554008	Bonded: #% increased Evasion Rating if you've consumed a Frenzy Charge Recently
r:3378643287	Bonded: #% increased Exposure Effect
r:2502507413	Bonded: #% increased Fire Damage
r:1787822486	Bonded: #% increased Flask Mana Recovery rate
r:1817052494	Bonded: #% increased Freeze Buildup
r:457982334	Bonded: #% increased Global Armour, Evasion and Energy Shield
r:708427389	Bonded: #% increased Global Physical Damage
r:155735928	Bonded: #% increased Glory generation
r:831559873	Bonded: #% increased Guard gained
r:3374444303	Bonded: #% increased Ignite Duration on Enemies
r:1857162058	Bonded: #% increased Ignite Magnitude
r:1112792773	Bonded: #% increased Immobilisation Buildup
r:970154089	Bonded: #% increased Impale Magnitude
r:2122116143	Bonded: #% increased Life Recovery Rate while your Companion is in your Presence
r:986696689	Bonded: #% increased Life Recovery from Flasks
r:2051864330	Bonded: #% increased Life Regeneration rate
r:2410766865	Bonded: #% increased Life Regeneration rate while Shapeshifted
r:4168500604	Bonded: #% increased Life and Mana Recovery from Flasks
r:2589309582	Bonded: #% increased Lightning Damage
r:3144895835	Bonded: #% increased Magnitude of Bleeding on You
r:3891661462	Bonded: #% increased Magnitude of Non-Damaging Ailments you inflict
r:2430860292	Bonded: #% increased Magnitude of Shock you inflict
r:2336012075	Bonded: #% increased Mana Cost Efficiency
r:532897212	Bonded: #% increased Mana Cost Efficiency while on Low Mana
r:2352183092	Bonded: #% increased Mana Recovery rate while your Companion is in your Presence
r:1007312071	Bonded: #% increased Mana Regeneration Rate
r:4106964676	Bonded: #% increased Movement Speed
r:3842722415	Bonded: #% increased Movement Speed while Sprinting
r:2140782379	Bonded: #% increased Parry Damage
r:561862007	Bonded: #% increased Parry Hit Area of Effect
r:3126632036	Bonded: #% increased Parry Range
r:2894111835	Bonded: #% increased Presence Area of Effect
r:2418344131	Bonded: #% increased Projectile Damage
r:1631975646	Bonded: #% increased Projectile Speed
r:3898665772	Bonded: #% increased Quantity of Gold Dropped by Slain Enemies
r:2729035954	Bonded: #% increased Reservation Efficiency of Companion Skills
r:1299166504	Bonded: #% increased Reservation Efficiency of Herald Skills
r:1342402057	Bonded: #% increased Reservation Efficiency of Minion Skills
r:1751756891	Bonded: #% increased Runic Ward Cost Efficiency
r:1396011622	Bonded: #% increased Runic Ward Regeneration Rate if you've dealt a Critical Hit Recently
r:2530800730	Bonded: #% increased Skill Effect Duration for Plant Skills
r:144568384	Bonded: #% increased Skill Speed while Shapeshifted
r:165746512	Bonded: #% increased Slowing Potency of Debuffs on You
r:2012253422	Bonded: #% increased Spirit
r:3435915371	Bonded: #% increased Spirit Reservation Efficiency
r:3038857346	Bonded: #% increased Stun Buildup
r:1756854510	Bonded: #% increased Stun Recovery
r:466741396	Bonded: #% increased Stun Threshold
r:597420223	Bonded: #% increased Stun buildup while Shapeshifted
r:3494229254	Bonded: #% increased Thorns Critical Damage Bonus
r:3266426611	Bonded: #% increased Thorns damage
r:542243093	Bonded: #% increased Warcry Cooldown Recovery Rate
r:1984345909	Bonded: #% increased Withered Magnitude
r:3331247603	Bonded: #% increased amount of Life Leeched
r:1236190486	Bonded: #% increased effect of Archon Buffs on you
r:1039491398	Bonded: #% increased effect of Fully Broken Armour
r:4267287107	Bonded: #% increased effects of Rage
r:3745435177	Bonded: #% increased maximum Energy Shield if you've consumed a Power Charge Recently
r:2246411426	Bonded: #% increased maximum Life
r:1586906534	Bonded: #% increased maximum Mana
r:3634438849	Bonded: #% increased maximum Runic Ward
r:826685275	Bonded: #% of Armour also applies to Elemental Damage while Shapeshifted
r:4108430531	Bonded: #% of Damage from Hits is taken from your Damageable Companion's Life before you
r:1479161975	Bonded: #% of Damage is taken from Mana before Life
r:264750496	Bonded: #% of Damage taken Recouped as Life
r:2100249038	Bonded: #% of Maximum Life Converted to Energy Shield
r:2561960218	Bonded: #% of Skill Mana Costs Converted to Life Costs
r:2174462855	Bonded: #% reduced Chill Duration on you
r:2849118560	Bonded: #% reduced Damage taken from Projectile Hits
r:2861770798	Bonded: #% reduced Freeze Duration on you
r:1441491952	Bonded: #% reduced Shock duration on you
r:3351086592	Bonded: #% to Chaos Resistance
r:3448627618	Bonded: #% to Cold Resistance
r:2566210581	Bonded: #% to Fire Resistance
r:3294435116	Bonded: #% to Lightning Resistance
r:4042480703	Bonded: #% to Maximum Cold Resistance
r:408302348	Bonded: #% to Maximum Fire Resistance
r:3788647247	Bonded: #% to Maximum Lightning Resistance
r:1134865274	Bonded: #% to Quality of all Skills
r:3257673347	Bonded: #% to Thorns Critical Hit Chance
r:953010920	Bonded: #% to all Elemental Resistances
r:1404850498	Bonded: #% to all Maximum Elemental Resistances while on full Runic Ward
r:859452080	Bonded: #% to maximum Block chance
r:103837384	Bonded: 1% more Runic Ward Regeneration rate per #% of maximum Runic Ward lost from Hits Recently, up to 100% more
r:2887309	Bonded: Add #% of maximum Energy Shield to your Ailment Threshold
r:503289274	Bonded: Add #% of maximum Energy Shield to your Stun Threshold
r:3308150554	Bonded: Adds # to # Fire damage to Attacks
r:1888719480	Bonded: Adds # to # Physical Damage
r:3738367433	Bonded: Adds # to # Physical Damage to Attacks
r:858934954	Bonded: Allies in your Presence Gain #% of Damage as Extra Chaos Damage
r:1799351208	Bonded: Allies in your Presence Regenerate #% of your Maximum Life per second
r:975988108	Bonded: Archon recovery period expires #% faster
r:859085781	Bonded: Attacks have #% to Critical Hit Chance
r:4012965551	Bonded: Banner Skills have #% increased Aura Magnitudes
r:1083521623	Bonded: Break #% increased Armour
r:2804691275	Bonded: Buffs on you expire #% faster
r:1568578715	Bonded: Charms gain # charge per Second
r:736977326	Bonded: Companions deal #% increased Damage
r:1816212773	Bonded: Companions have #% increased Area of Effect
r:750452124	Bonded: Companions have #% increased maximum Life
r:2342427527	Bonded: Companions in your Presence have #% to Chaos Resistance
r:589270455	Bonded: Curse zones erupt after #% increased delay
r:3475931631	Bonded: Damage Blocked is Recouped as Mana
r:4019240232	Bonded: Damage Penetrates #% Lightning Resistance
r:2691854696	Bonded: Damage of Enemies Hitting you is Unlucky if your Runic Ward has been damaged Recently
r:1729154880	Bonded: Enemies in your Presence are Hindered
r:807013157	Bonded: Every Rage also grants #% increased Spell Damage
r:2291075173	Bonded: Every five Rage also grants you #% increased Movement Speed
r:1482283017	Bonded: Fissure Skills have +# to Limit
r:1354252351	Bonded: Gain # Life per enemy killed
r:3816212813	Bonded: Gain # Rage on Melee Hit
r:3827088711	Bonded: Gain #% of Damage as Extra Chaos Damage
r:4153164936	Bonded: Gain #% of Damage as Extra Cold Damage
r:635535560	Bonded: Gain #% of Damage as Extra Physical Damage
r:1570901920	Bonded: Gain #% of Physical Damage as extra Chaos Damage
r:2269618934	Bonded: Gain #% of maximum Life as Extra maximum Runic Ward
r:1377764687	Bonded: Gain Finality for # seconds per Combo expended when using Skills
r:1256853273	Bonded: Hits against you have #% reduced Critical Damage Bonus
r:4058552370	Bonded: Invocated Spells have #% chance to consume half as much Energy
r:1773391344	Bonded: Invocated skills have #% increased Maximum Energy
r:1512261731	Bonded: Knocks Enemies Back on Hit
r:1584590139	Bonded: Leeches #% of maximum Life when you Cast a Spell
r:770512872	Bonded: Loads an additional bolt
r:4254029169	Bonded: Meta Skills have #% increased Reservation Efficiency
r:839375491	Bonded: Minions Revive #% faster
r:1728593484	Bonded: Minions deal #% increased Damage
r:129783399	Bonded: Minions have #% additional Physical Damage Reduction
r:3449499156	Bonded: Minions have #% increased Area of Effect
r:1611856026	Bonded: Minions have #% increased Cooldown Recovery Rate for Command Skills
r:834058335	Bonded: Minions have #% increased Movement Speed
r:4096059605	Bonded: Minions have #% increased maximum Life
r:901007505	Bonded: Minions have #% to all Elemental Resistances
r:3793026369	Bonded: Plants have a #% chance to immediately Overgrow when they enter your Presence for the first time
r:1597408611	Bonded: Prevent #% of Damage from Deflected Hits
r:1528013281	Bonded: Projectiles have #% chance for an additional Projectile when Forking
r:2905013875	Bonded: Recover #% of Maximum Mana when you collect a Remnant
r:1823959929	Bonded: Recover #% of maximum Life when one of your Minions is Revived
r:2420303482	Bonded: Regenerate # Runic Ward per second
r:3134782172	Bonded: Regenerate #% of maximum Energy Shield per second
r:1981392722	Bonded: Regenerate #% of maximum Life per second
r:839196018	Bonded: Regenerate #% of maximum Life per second while Sprinting
r:2549764820	Bonded: Regenerate #% of maximum Life per second while Surrounded
r:3373098634	Bonded: Remnants can be collected from #% further away
r:3227486464	Bonded: Remnants you create have #% increased effect
r:2721126863	Bonded: Skills which Empower an Attack have #% chance to not count that Attack
r:3286003349	Bonded: Storm Skills have +# to Limit
r:3493515042	Bonded: Sword Skills used from Ready Stance have #% chance to be Echoed
r:864484981	Bonded: Temporary Minion Skills have # to Limit of Minions summoned
r:1651083789	Bonded: Triggered Spells deal #% increased Spell Damage
r:3969727699	Bonded: Warcry Skills have #% increased Area of Effect
e:151300265	Bow Attacks Sacrifice a random Reviving Minion to fire # additional Arrows
e:3893788785	Bow Attacks consume #% of your maximum Life Flask Charges if possible to deal added Physical damage equal to #% of Flask's Life Recovery amount
definr:3885405204	Bow Attacks fire # additional Arrows
defir:2463230181	Bow Attacks have #% Surpassing chance to fire an additional Projectile
e:696675164	Bow Attacks that Sacrifice a Minion Gain #% of Damage as Extra Physical Damage
e:2070767599	Bow Attacks that Sacrifice a Minion are Pinning
i:625824234	Bow Rain Skills fire #% increased number of Projectiles
e:2734787892	Breach Hives in Map have an additional wave of Hiveborn Monsters
e:1217651243	Breaches expand to at least # metre in radius Breaches remain open while there are alive Breach Monsters
e:1210760818	Breaches have #% increased Monster density
e:2224050171	Breaches in Area contain # additional Clasped Hand
e:1090596078	Breaches in Area spawn #% increased Magic Monsters
e:1653625239	Breaches in Area spawn an additional Rare Monster
e:2224050171	Breaches in Map contain # additional Clasped Hand
e:1210760818	Breaches in Map have #% increased Pack Size
e:2504358770	Breaches in Map open and close #% faster
e:1090596078	Breaches in Map spawn #% increased Magic Monsters
e:1653625239	Breaches in Map spawn an additional Rare Monster
e:2504358770	Breaches open and close #% faster
defn:1776411443	Break #% increased Armour
ef:3419511257	Break #% of Armour on Heavy Stunning an Enemy
de:1103616075	Break Armour equal to #% of Physical Damage dealt
de:1286199571	Break Armour on Critical Hit with Spells equal to #% of Physical Damage dealt
e:3845528966	Break your Armour equal to #% of Physical Damage you deal with Hits
i:4270348114	Breaks # Armour on Critical Hit
ei:289086688	Breaks # Armour on Hit
e:949573361	Breaks Armour equal to #% of damage from Hits with this weapon
e:3831171903|24	Bulwark
i:1197524343	Buried Blades are Ancestrally Boosted
e:1617268696	Burning Enemies you kill have a #% chance to Explode, dealing a tenth of their maximum Life as Fire Damage
e:738592688	Can Allocate Passive Skills from the Mercenary's starting point
e:3116298775	Can Allocate Passive Skills from the Ranger's starting point
e:2218479786	Can Allocate Passive Skills from the Shadow's starting point
e:3359496001	Can Allocate Passive Skills from the Sorceress's starting point
e:1688294122	Can Allocate Passive Skills from the Templar's starting point
e:1359862146	Can Allocate Passive Skills from the Warrior's starting point
e:627896047	Can Attack as though using a One Handed Mace while both of your hand slots are empty Unarmed Attacks that would use an Equipped One Hand Mace's damage use this Item's damage
e:2500154144	Can Reroll Favours at Ritual Altars in your Maps twice as many times
e:1161337167	Can be modified while Corrupted
r:1963398329	Can have # additional Crafted Modifier
e:1135194732	Can have # additional Instilled Modifiers
e:3418590244	Can only be applied to Precursor Tower Maps Completing the Tower makes all nearby Maps accessible
r:1770091046	Can roll Berserking modifiers
r:3132681620	Can roll Chronomancy modifiers
r:2547063279	Can roll Decay modifiers
r:1676950499	Can roll Destruction modifiers
r:201332984	Can roll Marksman modifiers
i:129891052	Can roll Ring Modifiers
r:1927467683	Can roll Soul modifiers
e:4007482102	Can't use Body Armour
e:64726306	Can't use other Rings
e:1465760952	Cannot Block
e:474452755	Cannot Evade Enemy Attacks
e:4062529591	Cannot Immobilise enemies
e:1458880585	Cannot Regenerate Mana if you haven't dealt a Critical Hit Recently
en:1436284579	Cannot be Blinded
e:283649372	Cannot be Chilled
efr:876831634	Cannot be Frozen
e:300027826	Cannot be Heavy Stunned while Sprinting
er:331731406	Cannot be Ignited
e:4212255859	Cannot be Knocked Back
ei:1000739259	Cannot be Light Stunned
e:2252419505	Cannot be Light Stunned by Deflected Hits
e:4227400694	Cannot be Light Stunned while Channeling
e:3835551335	Cannot be Poisoned
e:491899612	Cannot be Shocked
e:1237409891	Cannot be Used manually
e:3674114622	Cannot be applied to Hunting Grounds
e:398335579	Cannot be used while Manifested
e:266106022	Cannot cause Immobilisation buildup
e:410952253	Cannot have Energy Shield
e:4056809290	Cannot inflict Elemental Ailments
i:3663551379	Cannot load or fire Ammunition
e:1580426064	Cannot use Life Flasks Non-Unique Life Flasks apply their Effects constantly Recovery from Life Flasks cannot be Instant Recovery from your Life Flasks cannot be applied to anything other than you
ei:1961849903	Cannot use Projectile Attacks
e:65135897	Cannot use Shield Skills
e:2598171606	Cannot use Warcries
e:4015291326	Cascadable Spells have #% chance to Echo
i:254952842	Catalysts can be applied to this item
definr:791928121	Causes #% increased Stun Buildup
ei:1559935218	Causes Daze buildup equal to #% of Damage dealt
er:769129523	Causes Double Stun Buildup
i:1541903247	Causes Enemies to Explode on Critical kill, for #% of their Life as Physical Damage
er:2957287092	Chance to Block Damage is Lucky
e:3544019921	Chance to Deflect Hits is Lucky if Stealth has broken Recently
e:1675120891	Chance to Deflect is Lucky while on Low Life
de:2733285506	Channelling Skills deal #% increased Damage
e:2315177528	Chaos Damage from Hits also Contributes to Electrocute Buildup
e:2973498992	Chaos Damage from Hits also Contributes to Freeze Buildup
e:2418601510	Chaos Damage from Hits also Contributes to Shock Chance
e:3560171665	Chaos Incarnate
e:3831171903|8	Chaos Inoculation
e:2439129490	Chaos Resistance is zero
e:992803088	Chaos Resistance of Enemies in your Presence is 0
dei:3480095574	Charms applied to you have #% increased Effect
e:4223521575	Charms cannot be Used
denr:185580205	Charms gain # charge per Second
e:2620375641	Charms use no Charges
ei:727004782	Cold Damage also Contributes to Bleeding Magnitude
e:1261612903	Cold Damage from Hits Contributes to Flammability and Ignite Magnitudes instead of Chill Magnitude or Freeze Buildup
e:1888494262	Cold Damage from Hits also Contributes to Flammability and Ignite Magnitudes
e:4207433208	Cold Resistance is unaffected by Area Penalties
defr:234296660	Companions deal #% increased Damage
e:2472650718	Companions deal #% increased damage per Idol in your Equipment
e:1067622524	Companions deal #% increased damage to your Marked targets
r:2882351629	Companions deal #% more Damage for each different type of dead Companion you have
r:226999623	Companions gain Onslaught for # second on Hitting your Marked targets
e:4191110791	Companions gain added Attack damage equal to #% of your main hand Weapon's damage
der:666077204	Companions have #% increased Attack Speed
defr:1805182458	Companions have #% increased maximum Life
r:4200448078	Companions in your Presence Gain #% of Damage as Extra Damage of a random Element
r:2652394701	Companions in your Presence gain # Rage on hit
r:1539508682	Companions in your Presence have #% to all Elemental Resistances
e:3831171903|13	Conduit
de:1938221597	Conquered Attribute Passive Skills also grant # to Dexterity
de:3116427713	Conquered Attribute Passive Skills also grant # to Intelligence
de:3871530702	Conquered Attribute Passive Skills also grant # to Strength
de:1119086588	Conquered Attribute Passive Skills also grant # to Tribute
de:2552484522	Conquered Attribute Passive Skills also grant # to all Attributes
de:970480050	Conquered Small Passive Skills also grant #% increased Armour
de:8816597	Conquered Small Passive Skills also grant #% increased Attack damage
de:2601021356	Conquered Small Passive Skills also grant #% increased Chaos damage
de:1283490138	Conquered Small Passive Skills also grant #% increased Elemental Ailment Threshold
de:4240116297	Conquered Small Passive Skills also grant #% increased Elemental Damage
de:2780670304	Conquered Small Passive Skills also grant #% increased Energy Shield
de:468694293	Conquered Small Passive Skills also grant #% increased Evasion Rating
de:4264952559	Conquered Small Passive Skills also grant #% increased Life Regeneration rate
de:1818915622	Conquered Small Passive Skills also grant #% increased Mana Regeneration rate
de:1829333149	Conquered Small Passive Skills also grant #% increased Physical damage
de:3038857426	Conquered Small Passive Skills also grant #% increased Spell damage
de:2475870935	Conquered Small Passive Skills also grant #% increased Stun Threshold
de:3343033032	Conquered Small Passive Skills also grant Minions deal #% increased damage
e:544018851	Consume 1 Crushing Pressure to Trigger Mountain's Wake every # seconds while moving
e:1499447468	Consume a Corpse in your Presence every # seconds
e:1857497347	Consume all Power Charges every 8 seconds to cause Mana Flasks to gain # Flask Charges per Power Charge Consumed
e:3148791135	Consume all Power Charges when you enter Stealth to gain equivalent Reaper's Touch
e:3108160764	Consumes all charges when used to grant Bloodwell for # seconds
e:900830418	Contains an additional Shrine to Romira
e:1683568809	Convert #% of Fire Damage with Mace Skills to Cold Damage
r:1496740334	Convert #% of Requirements to Dexterity
r:2913012734	Convert #% of Requirements to Intelligence
r:1556124492	Convert #% of Requirements to Strength
e:4274637468	Convert #% of maximum Life to twice as much Armour per 1% Chaos Resistance above 0%
e:2896801635	Convert 100% of maximum Energy Shield to maximum Divinity
e:3351912431	Convert All Armour to Evasion Rating
e:885925163	Copy a random Modifier from each enemy in your Presence when you Shapeshift to an Animal form Modifiers gained this way are lost after # seconds or when you next Shapeshift
defn:1658498488	Corrupted Blood cannot be inflicted on you
r:2139847597	Corrupting will always result in change
e:891466814	Create a Fragment of Divinity in your Presence every 4 seconds
e:3849649145	Creates Consecrated Ground on use
e:39209842	Creates Ignited Ground for 4 seconds when used, Igniting enemies as though dealing Fire damage equal to #% of your maximum Life
e:3831171903|26	Crimson Assault
r:935518591	Critical Hit chance is Lucky against Parried enemies
e:22175330	Critical Hits Break # Armour
e:1289045485	Critical Hits Ignore Enemy Monster Lightning Resistance
e:3571024603	Critical Hits Impale
e:62849030	Critical Hits Poison the enemy
e:1094937621	Critical Hits ignore Enemy Monster Elemental Resistances
e:2550130596	Critical Hits ignore non-negative Enemy Monster Elemental Resistances
e:1550131834	Critical Hits with Spells apply # Stack of Critical Weakness
ce:3731939127	Critical Hits with this weapon are Corrupting
ef:2996445420	Critical Strikes have Culling Strike
i:1503146834	Crushes Enemies on Hit
er:2524254339	Culling Strike
i:1574531783	Culling Strike (Local)
e:1158324489	Culling Strike against Frozen Enemies
i:2177210146	Culling Strike against Unique Enemies
e:2378065031	Curse Skills have #% increased Cast Speed
ef:1435748744	Curse Skills have #% increased Skill Effect Duration
e:939568070	Cursed Enemies you kill have a #% chance to explode, dealing a quarter of their maximum Life as Chaos damage
e:3751072557	Curses have no Activation Delay
e:4275855121	Curses you inflict are reflected back to you
e:1367119630	Curses you inflict can affect Hexproof Enemies
e:2609822974	Curses you inflict have infinite Duration
e:1793470535	Curses you inflict ignore Curse limit
e:986616727	Curses you inflict spread to enemies within 3 metres when Cursed enemy dies
e:3614871769	DNT-UNUSED Life Recovery from Flasks applies to Runic Ward instead during Effect
de:1441405520	Dagger Skills have #% chance to double number of Projectiles fired
er:2875218423	Damage Blocked is Recouped as Mana
defn:3417711605	Damage Penetrates #% Cold Resistance
cef:2101383955	Damage Penetrates #% Elemental Resistances
defn:2653955271	Damage Penetrates #% Fire Resistance
defn:818778753	Damage Penetrates #% Lightning Resistance
i:3868391335	Damage of Ambushing Hits with this weapon is Lucky
e:3753748365	Damage of Enemies Hitting you is Unlucky while you are on Low Life
e:2894895028	Damage over Time bypasses your Energy Shield While not on Full Life, Sacrifice #% of maximum Mana per Second to Recover that much Life
e:2886108529	Damage over Time cannot bypass your Energy Shield
e:2432200638	Damage taken Recouped as Life is also Recouped as Energy Shield
def:538241406	Damaging Ailments deal damage #% faster
e:3550545679	Damaging Attacks which do not already consume Endurance Charges consume an Endurance Charges if able to Critically Hit
e:1015911408	Damaging Attacks which do not already consume Endurance Charges consume an Endurance Charges if able to Gain #% of damage as Chaos damage
ei:2933846633 def:3146310524	Dazes on Hit
er:4258409981	Deal #% increased Damage with Hits to Rare or Unique Enemies for each second they've ever been in your Presence, up to a maximum of 200%
er:1993713050	Deal #% of Overkill damage to enemies within 2 metres of the enemy killed
e:3011624672	Deal Physical damage equal to #% of target's Corrupted Blood when inflicting Parried
e:2998305364	Deal no Elemental Damage
e:2107791433	Deal your Thorns Damage to Enemies you Stun with Melee Attacks
e:3311259821	Deals #% of current Mana as Chaos Damage to you when Effect ends
cef:541021467	Debilitate Enemies on Hit while you have an Emerald and a Sapphire socketed in your tree
defr:1238227257	Debuffs on you expire #% faster
en:3650992555	Debuffs you inflict have #% increased Slow Magnitude
e:3872034802	Decimating Strike
e:679087890	Defend against Hits as though you had #% more Armour per 1% current Energy Shield
e:1539671749	Defend with #% of Armour while you have Energy Shield
e:3387008487	Defend with 200% of Armour
e:3138344128	Defend with 200% of Armour during effect
e:1345835998	Deferring Favours at Ritual Altars in Area costs #% increased Tribute
e:1345835998	Deferring Favours at Ritual Altars in Map costs #% increased Tribute
e:1908417550	Deflect all Hits you take while you have Endurance Charges
e:1870879728	Deflecting grants a Frenzy Charge if you haven't Deflected Recently
e:3428124128	Delirious Monsters Killed in Area provide #% increased Reward Progress
e:3428124128	Delirious Monsters Killed in Map provide #% increased Reward Progress
e:3962960008	Delirium Encounters in Area are #% more likely to spawn Unique Bosses
e:1770833858	Delirium Encounters in Area have #% chance to generate an additional Reward
e:3962960008	Delirium Encounters in Map are #% more likely to spawn Unique Bosses
e:1770833858	Delirium Encounters in affected Map have #% chance to generate an additional Reward
e:1769611692	Delirium Fog in Area applies #% increased Deliriousness to Players
e:3350944114	Delirium Fog in Area dissipates #% faster
e:1174954559 e:3226351972	Delirium Fog in Area lasts # additional seconds before dissipating
e:551040294	Delirium Fog in Area spawns #% increased Fracturing Mirrors
e:1769611692	Delirium Fog in Map applies #% increased Deliriousness to Players
e:3350944114	Delirium Fog in Map dissipates #% faster
e:1174954559 e:3226351972	Delirium Fog in Map lasts # additional seconds before dissipating
e:551040294	Delirium Fog in Map spawns #% increased Fracturing Mirrors
e:900933517	Delirium Fog in Map spawns #% increased Mirror Shards
e:1084853859	Delirium Fog in your Maps never dissipates
e:3465791711	Delirium Monsters in Area have #% increased Pack Size
e:3465791711	Delirium Monsters in Map have #% increased Pack Size
r:1933674044	Destroys all Augment Sockets on the item to create a Jewel Socket
e:2971398565	Divine Flight
e:3518087336	Dodge Roll avoids all Hits
e:1298316550	Dodge Roll passes through Enemies
r:1931730620	Drop Blood Ground while moving, dealing 25% of your maximum Life per second as Physical Damage
e:2356156926	Drop Ignited Ground while moving, which lasts 8 seconds and Ignites as though dealing Fire Damage equal to #% of your maximum Life
e:65133983	Drop Shocked Ground while moving, lasting 8 seconds
e:3891922348	Each Arrow fired is a Crescendo, Splinter, Reversing, Diamond, Covetous, or Blunt Arrow
r:426207520	Each Runic Inscription from your Curse Skills causes you to Regenerate Mana per second equal to #% of that Skill's Mana Cost
e:2103621252	Eat a Soul when you Hit a Unique Enemy, no more than once every second
e:1393838912	Eat a Soul when you Hit an enemy with an Open Weakness
e:2932359713	Effect is not removed when Unreserved Life is Filled
e:3969608626	Effect is not removed when Unreserved Mana is Filled
e:2262736444 e:3831171903|9	Eldritch Battery
e:1000566389	Elemental Ailment Threshold is increased by Uncapped Chaos Resistance
e:1370804479	Elemental Ailments other than Freeze you inflict are Reflected to you
e:2678924815	Elemental Damage from Hits Contributes to Flammability, Ignite, and Chill Magnitudes, Freeze Buildup, and Shock Chance
e:3831171903|23	Elemental Equilibrium
e:3831171903|36	Embrace the Night
e:3831171903|38	Emergency Aid
def:1569101201	Empowered Attacks deal #% increased Damage
ce:1027907703	Empowered Spells are Corrupting
i:3376302538	Empowers the Map Boss of a Map # use remaining
e:3119292058	Enemies Chilled by your Hits can be Shattered as though Frozen
e:1816894864	Enemies Chilled by your Hits increase damage taken by Chill Magnitude
e:849085925	Enemies Frozen by you take #% increased Damage
de:1746561819	Enemies Hindered by you take #% increased Chaos Damage
de:212649958	Enemies Hindered by you take #% increased Elemental Damage
de:359357545	Enemies Hindered by you take #% increased Physical Damage
e:1613322341	Enemies Immobilised by you take #% less Damage
e:485544159	Enemies Pinned by you are Pacified
e:381470861	Enemies are Culled on Block
e:3868746097	Enemies have an Accuracy Penalty against you based on Distance
r:25786091	Enemies have no Critical Damage Bonus for # seconds after you Blind them
e:1224838456	Enemies in your Presence Gain #% of Damage as Extra Chaos Damage
e:468239242	Enemies in your Presence Gain #% of their Physical Damage as Extra Fire Damage
e:2786852525	Enemies in your Presence Resist Elemental Damage based on their Lowest Resistance
e:1464727508 e:2080373320	Enemies in your Presence are Blinded
e:2890401248	Enemies in your Presence are Hindered
e:1433051415	Enemies in your Presence are Ignited as though dealt # Base Fire Damage
e:3491722585	Enemies in your Presence are Intimidated
e:219621047	Enemies in your Presence are Slowed by #%
e:1285684287	Enemies in your Presence count as being on Low Life
e:3628041050	Enemies in your Presence gain 1 Gruelling Madness each second
e:990363519	Enemies in your Presence have #% to Fire Resistance
e:724806967	Enemies in your Presence have Exposure
e:1546580830	Enemies in your Presence have Lightning Resistance equal to yours
e:1827379101	Enemies in your Presence have additional Power equal to their Gruelling Madness
e:1953536251	Enemies in your Presence have at least #% of Life Reserved
e:265561984	Enemies in your Presence have double Power
e:83011992	Enemies in your Presence have no Elemental Resistances
e:1576794517	Enemies in your Presence killed by anyone count as being killed by you instead
ef:1427421137	Enemies in your Storms have #% to all Elemental Resistances
e:2256799691	Enemies killed with this Weapon explode, dealing #% of their maximum Life as Physical Damage per Impale on them to targets within 2 metres
e:221714616	Enemies take #% increased Cold Damage for each time you have Consumed Freeze from them in the past 8 seconds
e:1509533589	Enemies take #% increased Damage for each Elemental Ailment type among your Ailments on them
r:4111745607	Enemies which are on Full Life cannot Evade your Hits
r:3370077792	Enemies you Critically Hit get #% increased Life Regeneration Rate for 4 seconds
der:1772929282	Enemies you Curse have #% to Chaos Resistance
r:1984310483	Enemies you Curse take #% increased Damage
e:3255641592	Enemies you Heavy Stun are permanently Crushed
e:1903717236	Enemies you Hinder are Dazed
de:2083058281	Enemies you Mark take #% increased Damage
de:1776945532	Enemies you kill have a #% chance to explode, dealing a quarter of their maximum Life as Chaos damage
e:2051332707	Enemies you kill while they are affected by Abyssal Wasting grant #% increased Flask Charges
e:1994321115	Enemy Critical Hit Chance against you is Unlucky
e:793801176	Energy Generation is doubled
e:1419390131	Energy Shield Recharge is not interrupted by Damage if Recharge began Recently
r:2241849004	Energy Shield Recharge starts after spending a total of 2000 Mana, no more than once every 2 seconds
e:1056492907	Energy Shield Recharge starts on use
e:2402413437	Energy Shield Recharge starts when you use a Mana Flask
e:2147773348	Energy Shield is increased by Uncapped Cold Resistance
e:1811098987	Engage applies Parried on Hit while in Off-hand Hits do not remove the Parried Debuff while in your Main Hand All Hits count as Consuming the Parried Debuff while in your Main Hand
de:752930724	Equipment and Skill Gems have #% increased Attribute Requirements
e:2480151124	Equipment has no Attribute Requirements
e:1987995822	Essence Monsters in Map are Bloodbound
e:3831171903|15	Eternal Youth
e:1272938854	Evasion Rating is doubled if you have not been Hit Recently
e:3013194536	Evasion Rating is doubled while Sprinting
e:419098854	Evasion Rating is increased by Uncapped Lightning Resistance
e:145598447	Everlasting Sacrifice
e:2625554454 e:2879778895	Every 10 seconds, gain a random non-damaging Shrine buff for 20 seconds
e:1910039112	Every 3 seconds during Effect, deal #% of Mana spent in those seconds as Chaos Damage to Enemies within 3 metres
e:3764198549	Every 3 seconds, Consume a nearby Corpse to Recover #% of maximum Life
e:2262081212	Every 4 seconds, Recover 4 Life for every 0.5 Life Recovery per second from Regeneration
r:1963589548	Every 4 seconds, gain Guard equal to #% of maximum Runic Ward for 2 seconds
er:1895552497	Every 5 Rage also grants #% of Damage taken Recouped as Life
e:1861029758	Every Rage also Grants #% increased Freeze Buildup
er:990861711	Every Rage also grants # Life Regeneration per second
e:2604813697	Every Rage also grants # Life gained per enemy killed
e:2760493352	Every Rage also grants # to # Added Physical Damage to Melee Attacks
er:2995914769	Every Rage also grants #% increased Armour
er:352044736	Every Rage also grants #% increased Stun Threshold
e:70236565	Every Rage also grants #% increased physical Damage Taken
e:2224139044	Every second Slam Skill you use while Shapeshifted is Ancestrally Boosted Every second Strike Skill you use while Shapeshifted is Ancestrally Boosted
i:3326854490	Every second, gain a Verisium Infusion
e:1052498387	Every second, inflicts Critical Weakness on enemies in your Presence for # second
i:3239978999	Excavated Chests have a #% chance to contain twice as many Items
e:636464211	Excess Life Recovery added as Guard for # seconds
e:999436592	Excess Life Recovery from Leech is applied to Energy Shield
e:144770454	Expedition Monsters in your Maps spawn with half of their Life missing
e:1183698646	Expeditions contain 1 Additional Boss encased in ice in Map
e:1109460697	Expeditions contain 1 Additional Verisium Sentry in Map
e:2852112245	Expeditions contain 1 Vaal Relic in Map
e:181823691	Expeditions contain 1 buried Strongbox in Map
e:779964546	Expeditions have +#% Surpassing chance to Duplicate Runic Monsters in Map
e:3653794255	Expeditions have +#% Surpassing chance to contain an additional Verisium Remnant
e:3753446846	Expeditions in Area have # Remnants
e:3753446846	Expeditions in Map have # Remnant
e:1524607418	Extra blood
e:3403461239	Extra gore
e:4116806996	Extracting Impales causes you to recover #% of Extracted damage as life over 4 seconds
i:1540359657	Extracts an additional Impale on Hit
i:2515915065	Fangs of Agnar inflicts Bleeding
e:28208665	Favours Deferred at Ritual Altars in Area reappear #% sooner
e:28208665	Favours Deferred at Ritual Altars in Map reappear #% sooner
e:937291386	Favours Rerolled at Ritual Altars in Area have #% chance to cost no Tribute
e:937291386	Favours Rerolled at Ritual Altars in Map have #% chance to cost no Tribute
e:1228222525	Favours at Ritual Altars in Area costs #% increased Tribute
e:3004635554	Feral
ei:2880620593	Final Strikes can be performed twice in succession
e:1221641885	Fire Damage also Contributes to Bleeding Magnitude
e:2949096603	Fire Damage from Hits Contributes to Shock Chance instead of Flammability and Ignite Magnitudes
e:3247805335	Fire Resistance is unaffected by Area Penalties
ei:2439995214	Fissures Branch an additional time
er:1540254896	Flammability Magnitude is doubled
e:3983164891	Flammability cannot be inflicted on you
e:265717301	Flasks do not recover Life
cdefir:731781020	Flasks gain # charges per Second
def:3127297696	Fragment Skills deal #% increased Damage
efi:1799735797	Freeze you inflict can be Consumed # times before being removed
e:2260055669	Freezes Enemies that are on Full Life
e:4029077262	Freezes targets with Opening Blows, no more than once per enemy
e:3278008231	Fully Armour Broken enemies you kill with Hits Shatter
e:985081054	Gain # Daresso's Dance whenever you Consume a Frenzy Charge
ef:3834562438	Gain # Darkness on Hit with Chaos Skills
r:3444646646	Gain # Druidic Prowess when you Heavy Stun a Rare or Unique Enemy
e:3841984913	Gain # Fragile Regrowth each second
er:2443032293	Gain # Guard for 0.5 seconds per Combo expended when using Skills
e:59125586	Gain # Leviathan Scales for each Endurance Charge you consume
e:2143941402	Gain # Life Flask Charges when you Consume a Corpse
defir:2797971005	Gain # Life per Enemy Hit with Attacks
definr:3695891184	Gain # Life per enemy killed
e:1270348759	Gain # Mana Flask Charges when you Consume a Corpse
er:820939409	Gain # Mana per Enemy Hit with Attacks
definr:1368271171	Gain # Mana per enemy killed
e:2258007247	Gain # Rage on Hit
cdefr:2709367754	Gain # Rage on Melee Hit
e:630587372	Gain # Rage per second while Sprinting
er:1466716929	Gain # Rage when Critically Hit by an Enemy
defr:3292710273	Gain # Rage when Hit by an Enemy
e:555311715	Gain # Rage when Hit by an Enemy during effect
e:3342433734	Gain # Rage when any Life Flask effect ends if you have at least 200 Strength
e:2934385135	Gain # Rage when you kill an enemy affected by Abyssal Wasting
e:2781016368	Gain # Reaper's Touch per Power of slain Rare or Unique Enemies
i:2674287432	Gain # Reckoning when Hit by an Enemy
ei:3863309166	Gain # Tailwind when you enter Stealth
e:3633615598	Gain # Valour for every metre travelled
e:2952939159	Gain # Volatility when you kill an enemy affected by Abyssal Wasting
e:276836516	Gain #% increased Critical Hit Chance each second, up to #%. This Critical Hit Chance is lost whenever you Critically Hit
e:2469544361	Gain #% of Cold damage as Extra Fire damage per 1% Chill Magnitude on enemy
e:997343726	Gain #% of Damage as Chaos Damage per Undead Minion
cdefnr:3398787959	Gain #% of Damage as Extra Chaos Damage
ce:4011431182	Gain #% of Damage as Extra Chaos Damage while you are missing Runic Ward
cdefr:2505884597	Gain #% of Damage as Extra Cold Damage
e:2679696726	Gain #% of Damage as Extra Cold Damage against Frozen targets
ce:2888350852	Gain #% of Damage as Extra Cold Damage while you are missing Runic Ward
cdef:825116955	Gain #% of Damage as Extra Cold Damage with Spells
r:3617669804	Gain #% of Damage as Extra Damage of a random Element
r:3557924960	Gain #% of Damage as Extra Damage of a random Element per Rune Socketed in Equipped Items
r:731403740	Gain #% of Damage as Extra Damage of all Elements
cdefr:3015669065	Gain #% of Damage as Extra Fire Damage
e:3197803470	Gain #% of Damage as Extra Fire Damage per Sacrificial Flame
cef:589361270	Gain #% of Damage as Extra Fire Damage while you are missing Runic Ward
cdef:1321054058	Gain #% of Damage as Extra Fire Damage with Spells
cdefr:3278136794	Gain #% of Damage as Extra Lightning Damage
e:1629698196	Gain #% of Damage as Extra Lightning Damage against Frozen targets
ce:457920946	Gain #% of Damage as Extra Lightning Damage while you are missing Runic Ward
cdef:323800555	Gain #% of Damage as Extra Lightning Damage with Spells
cdef:4019237939	Gain #% of Damage as Extra Physical Damage
r:1693515857	Gain #% of Damage as Extra Physical Damage per ten percent missing Mana
cef:1158842087	Gain #% of Elemental Damage as Extra Cold Damage
e:701564564	Gain #% of Elemental Damage as Extra Fire Damage
e:3550887155	Gain #% of Elemental Damage as Extra Lightning Damage
e:3846708615	Gain #% of Evasion Rating as extra Ailment Threshold
ei:1546604934	Gain #% of Evasion Rating as extra Armour
de:514290151	Gain #% of Maximum Mana as Armour
cdef:758893621	Gain #% of Physical Damage as Extra Cold Damage
e:915546383	Gain #% of Physical Damage as Extra Damage of a random Element
er:1936645603	Gain #% of Physical Damage as Extra Fire Damage
e:2771095426	Gain #% of damage as Fire damage per 1% Chance to Block
r:2621116283	Gain #% of damage as Fire damage per 2% Chance to Block
ef:1228337241	Gain #% of maximum Life as Extra maximum Energy Shield
r:386720106	Gain #% of maximum Life as Extra maximum Runic Ward
e:3027830452	Gain #% of maximum Mana as Extra maximum Energy Shield
e:796381300	Gain 0% to #% increased Movement Speed at random when Hit, until Hit again
e:4088220207	Gain 1 Crushing Pressure every # seconds while stationary, up to a maximum of 15
e:2482970488	Gain 1 Dark Whisper every second there is a Cursed Enemy in your Presence
er:1273508088	Gain 1 Druidic Prowess for every 20 total Rage spent
r:901336307	Gain 1 Endurance Charge on reaching Low Life, only once every 2 seconds
e:2316395378	Gain 1 Entropic Wasting every # seconds if you haven't Perfectly Timed a Skill Recently
e:4128965096	Gain 1 Explosive Rhythm every # time you use a Grenade Skill Remove all Explosive Rhythm on reaching 10 to gain Explosive Fervour for 10 Seconds
e:3775736880	Gain 1 Fear Incarnate when you Cull a target
e:1572579203	Gain 1 Frenzy Charge every # second while at maximum Sacrificial Flame
e:4128314868	Gain 1 Leviathan Scale every # seconds
e:513139186	Gain 1 Magic Barrier when you inflict Parried
e:343703314	Gain 1 Runefather's Boast per Power of targets affected by Runefather's Challenge you kill
e:3492740640	Gain 1 Runic Binding on Hit with Spells, no more than once every 0.5 seconds Lose all Runic Bindings when you Shapeshift to gain that much Unbound Potential
i:518587835	Gain 1 Tailwind after expending a total of # Combo
i:1870821854	Gain Accuracy Rating equal to your Intelligence
e:3625518318	Gain Arcane Surge when a Minion Dies
e:3445551832	Gain Arcane Surge when you use a Mana Flask
r:3903510399	Gain Armour equal to #% of Life Lost from Hits in the past 8 seconds
e:1435496528	Gain Cold Thorns Damage equal to #% of your maximum Mana
e:2274473678	Gain Combo from all Attack Hits
e:1752419596	Gain Deflection Rating equal to #% of Armour
defir:3033371881	Gain Deflection Rating equal to #% of Evasion Rating
e:1240366329	Gain Deflection Rating equal to #% of Missing Armour
e:4010198893	Gain Finality for # seconds per Combo expended when using Skills
e:331546874	Gain Fortified when you Block a Hit while your Shield is Raised
r:3863682550	Gain Guard equal to #% of maximum Life for 4 seconds on taking Savage Hit
e:469006068	Gain Guard equal to #% of missing Energy Shield for 4 seconds when you Dodge Roll
e:3069759106	Gain Guard equal to Current Runic Ward for # seconds when Effect ends
e:934192761	Gain Guard for 4 seconds equal to #% of Damage Blocked
r:2444976134	Gain Maximum Energy Shield equal to #% of total Strength Requirements of Equipped Armour Items
r:1811977226	Gain Onslaught for # seconds when your Marks Activate
e:3605616594	Gain Onslaught for 4 seconds when a Minion Dies
e:2148576938	Gain Overencumbrance for 4 seconds when you Dodge Roll
e:2163764037	Gain Physical Thorns damage equal to #% - #% of maximum Life
de:1793740180	Gain Physical Thorns damage equal to #% of Item Armour on Equipped Body Armour
e:2949855061	Gain Redblade Ferocity for # second when your Warcry counts at least # Power
e:1637915465	Gain Sand-Ingrained after inflicting a total of # Wind Blades
e:2601181360	Gain Sand-Ingrained after using a Skill from Ready Stance
e:2459662130	Gain Tailwind on Critical Hit, no more than once per second
e:2468063514	Gain Unholy Might for # second when your Minions Revive
e:2931872063	Gain Volatility on Critical Hit
e:2568794419	Gain a Power Charge every # seconds while Sprinting
e:1099200124	Gain a Power Charge every Second if you haven't lost Power Charges Recently
e:2284588585	Gain a random Charge on reaching Maximum Rage, no more than once every # seconds
e:1428343098	Gain additional maximum Life equal to #% of the Item Energy Shield on Equipped Body Armour
r:1995345015	Gain maximum Runic Ward equal to #% of this Weapon's maximum damage
e:4187571952	Gain no inherent bonus from Intelligence
e:1873752457	Gains # Charges per Second
e:3213228749	Gains # Charges when you use a skill per 1% of maximum Life in that Skill's Upfront Cost
i:3397399321	Gains # to # Added Chaos damage per Rage
i:1847989409	Generate # Glory when Hit by an Enemy
defi:1702986429	Generate # Glory when you kill an enemy
e:1875158664 e:3831171903|2	Giant's Blood
e:3831171903|22 e:4266776872	Glancing Blows
e:3418580811|24	Glorifying the defilement of # souls in tribute to Amanamu Passives in radius are Conquered by the Abyssals Desecration makes this item unstable
e:3418580811|25	Glorifying the defilement of # souls in tribute to Kulemak Passives in radius are Conquered by the Abyssals Desecration makes this item unstable
e:3418580811|26	Glorifying the defilement of # souls in tribute to Kurgal Passives in radius are Conquered by the Abyssals Desecration makes this item unstable
e:3418580811|27	Glorifying the defilement of # souls in tribute to Tecrod Passives in radius are Conquered by the Abyssals Desecration makes this item unstable
e:3418580811|28	Glorifying the defilement of # souls in tribute to Ulaman Passives in radius are Conquered by the Abyssals Desecration makes this item unstable
def:821021828	Grants # Life per Enemy Hit
in:1725749947	Grants # Rage on Hit
e:2416869319	Grants #% of Life Recovery to Minions
i:1415421363	Grants #% of this item's Armour to Allies in your Presence
i:958696139	Grants 1 additional Skill Slot
e:2541588780|11	Grants Greater Aegis Affinity
e:2541588780|13	Grants Greater Agility Affinity
e:2541588780|8	Grants Greater Anima Affinity
e:2541588780|16	Grants Greater Arcana Affinity
e:2541588780|15	Grants Greater Assault Affinity
e:2541588780|19	Grants Greater Bewitchment Affinity
e:2541588780|17	Grants Greater Defiance Affinity
e:2541588780|10	Grants Greater Elusion Affinity
e:2541588780|4	Grants Greater Entropy Affinity
e:2541588780|3	Grants Greater Fulmination Affinity
e:2541588780|2	Grants Greater Glacial Affinity
e:2541588780|5	Grants Greater Impact Affinity
e:2541588780|14	Grants Greater Influence Affinity
e:2541588780|6	Grants Greater Leadership Affinity
e:2541588780|12	Grants Greater Menace Affinity
e:2541588780|1	Grants Greater Molten Affinity
e:2541588780|9	Grants Greater Resilience Affinity
e:2541588780|7	Grants Greater Vitae Affinity
e:2541588780|18	Grants Greater Wasting Affinity
e:1867001943|11	Grants Lesser Aegis Affinity
e:1867001943|13	Grants Lesser Agility Affinity
e:1867001943|8	Grants Lesser Anima Affinity
e:1867001943|16	Grants Lesser Arcana Affinity
e:1867001943|15	Grants Lesser Assault Affinity
e:1867001943|19	Grants Lesser Bewitchment Affinity
e:1867001943|17	Grants Lesser Defiance Affinity
e:1867001943|10	Grants Lesser Elusion Affinity
e:1867001943|4	Grants Lesser Entropy Affinity
e:1867001943|3	Grants Lesser Fulmination Affinity
e:1867001943|2	Grants Lesser Glacial Affinity
e:1867001943|5	Grants Lesser Impact Affinity
e:1867001943|14	Grants Lesser Influence Affinity
e:1867001943|6	Grants Lesser Leadership Affinity
e:1867001943|12	Grants Lesser Menace Affinity
e:1867001943|1	Grants Lesser Molten Affinity
e:1867001943|9	Grants Lesser Resilience Affinity
e:1867001943|7	Grants Lesser Vitae Affinity
e:1867001943|18	Grants Lesser Wasting Affinity
e:3850797892|20	Grants Moderate Adjuration Affinity
e:3850797892|30	Grants Moderate Aegis Affinity
e:3850797892|35	Grants Moderate Agility Affinity
e:3850797892|37	Grants Moderate Alacrity Affinity
e:3850797892|56	Grants Moderate Anemia Affinity
e:3850797892|25	Grants Moderate Anima Affinity
e:3850797892|5	Grants Moderate Arctic Affinity
e:3850797892|42	Grants Moderate Bastion Affinity
e:3850797892|43	Grants Moderate Berserk Affinity
e:3850797892|57	Grants Moderate Bewitchment Affinity
e:3850797892|45	Grants Moderate Boast Affinity
e:3850797892|19	Grants Moderate Bond Affinity
e:3850797892|9	Grants Moderate Charged Affinity
e:3850797892|53	Grants Moderate Conduction Affinity
e:3850797892|14	Grants Moderate Crushing Affinity
e:3850797892|51	Grants Moderate Dispersion Affinity
e:3850797892|29	Grants Moderate Elusion Affinity
e:3850797892|41	Grants Moderate Enhancement Affinity
e:3850797892|10	Grants Moderate Entropy Affinity
e:3850797892|44	Grants Moderate Flow Affinity
e:3850797892|7	Grants Moderate Fulmination Affinity
e:3850797892|6	Grants Moderate Gelid Affinity
e:3850797892|4	Grants Moderate Glacial Affinity
e:3850797892|18	Grants Moderate Horde Affinity
e:3850797892|23	Grants Moderate Hunger Affinity
e:3850797892|49	Grants Moderate Idolatry Affinity
e:3850797892|3	Grants Moderate Infernal Affinity
e:3850797892|38	Grants Moderate Influence Affinity
e:3850797892|31	Grants Moderate Initiative Affinity
e:3850797892|52	Grants Moderate Insulation Affinity
e:3850797892|12	Grants Moderate Lancing Affinity
e:3850797892|17	Grants Moderate Leadership Affinity
e:3850797892|59	Grants Moderate Liturgy Affinity
e:3850797892|32	Grants Moderate Marksman Affinity
e:3850797892|1	Grants Moderate Molten Affinity
e:3850797892|46	Grants Moderate Monument Affinity
e:3850797892|40	Grants Moderate Morale Affinity
e:3850797892|54	Grants Moderate Order Affinity
e:3850797892|15	Grants Moderate Osteomancy Affinity
e:3850797892|50	Grants Moderate Principle Affinity
e:3850797892|33	Grants Moderate Reaper Affinity
e:3850797892|28	Grants Moderate Resilience Affinity
e:3850797892|16	Grants Moderate Root Affinity
e:3850797892|58	Grants Moderate Ruination Affinity
e:3850797892|24	Grants Moderate Sanguimancy Affinity
e:3850797892|27	Grants Moderate Satiety Affinity
e:3850797892|2	Grants Moderate Scorching Affinity
e:3850797892|47	Grants Moderate Siege Affinity
e:3850797892|34	Grants Moderate Skulking Affinity
e:3850797892|48	Grants Moderate Slinger Affinity
e:3850797892|8	Grants Moderate Static Affinity
e:3850797892|13	Grants Moderate Subdual Affinity
e:3850797892|22	Grants Moderate Thirst Affinity
e:3850797892|36	Grants Moderate Tumble Affinity
e:3850797892|39	Grants Moderate Vigour Affinity
e:3850797892|55	Grants Moderate Virulence Affinity
e:3850797892|11	Grants Moderate Viscera Affinity
e:3850797892|21	Grants Moderate Vitae Affinity
e:3850797892|26	Grants Moderate Welling Affinity
e:618665892	Grants Onslaught during effect
ef:3945050822	Grants Skill: Decompose
ef:309313137	Grants Skill: Heart of Ice
ef:969061981	Grants Skill: Impurity
s:abyssal_pact	Grants Skill: Level # Abyssal Pact
s:triggered_explosive_growth_spell_on_drench	Grants Skill: Level # Accelerated Growth
s:alchemists_boon	Grants Skill: Level # Alchemist's Boon
s:anchor_drop	Grants Skill: Level # Anchor Drop
s:arcane_parry	Grants Skill: Level # Arcane Parry
s:archmage	Grants Skill: Level # Archmage
s:new_new_arctic_armour	Grants Skill: Level # Arctic Armour
s:arctic_cyclone	Grants Skill: Level # Arctic Cyclone
s:arctic_tomb	Grants Skill: Level # Arctic Tomb
s:arohongui_blood_moon	Grants Skill: Level # Arohongui's Bloodmoon
s:attrition	Grants Skill: Level # Attrition
s:azmerian_swarm	Grants Skill: Level # Azmerian Swarms
s:summon_azmerian_wolf	Grants Skill: Level # Azmerian Wolf
s:barkskin	Grants Skill: Level # Barkskin
s:barrier_invocation	Grants Skill: Level # Barrier Invocation
s:bastion_of_light	Grants Skill: Level # Bastion of Light
s:batwing_brume	Grants Skill: Level # Batwing Brume
s:beetle_swarm	Grants Skill: Level # Beetle Swarm
s:berserk	Grants Skill: Level # Berserk
s:black_powder_blitz_reservation	Grants Skill: Level # Black Powder Blitz
s:blazing_glare	Grants Skill: Level # Blazing Glare
s:blazing_vortex	Grants Skill: Level # Blazing Vortex
s:blessing_of_lunaris	Grants Skill: Level # Blessing of Lunaris
s:blink s:blink_reservation	Grants Skill: Level # Blink
s:triggered_blood_nova_from_life_flask	Grants Skill: Level # Blood Nova
s:triggered_sand_disk_blood_ground	Grants Skill: Level # Blood Pool
s:blood_sacrifice	Grants Skill: Level # Blood Sacrifice
s:triggered_blood_moon_crystal	Grants Skill: Level # Bloodmoon Crystals
s:bone_blast	Grants Skill: Level # Bone Blast
s:bonespear_field	Grants Skill: Level # Bonespear Field
s:briarpatch	Grants Skill: Level # Briarpatch
s:bunkerbuster	Grants Skill: Level # Bunkerbuster
s:flame_effigy	Grants Skill: Level # Burning Effigy
s:exploding_poison_toad	Grants Skill: Level # Bursting Fen Toad
s:hyena_cackle	Grants Skill: Level # Cackling Companions
s:candlemakers_incinerate_player	Grants Skill: Level # Candlemaker's Incinerate
s:cast_on_block	Grants Skill: Level # Cast on Block
s:cast_on_charm_use	Grants Skill: Level # Cast on Charm Use
s:cast_on_critical_strike	Grants Skill: Level # Cast on Critical
s:cast_on_dodge	Grants Skill: Level # Cast on Dodge
s:cast_on_elemental_ailment	Grants Skill: Level # Cast on Elemental Ailment
s:cast_on_minion_death	Grants Skill: Level # Cast on Minion Death
s:chaosbolt	Grants Skill: Level # Chaos Bolt
s:chaos_surge	Grants Skill: Level # Chaotic Surge
s:charge_regulation	Grants Skill: Level # Charge Regulation
s:chayulas_grasp	Grants Skill: Level # Chayula's Grasp
s:cloak_of_darkness	Grants Skill: Level # Cloak of Darkness
s:coiling_bolts	Grants Skill: Level # Coiling Bolts
s:combat_frenzy	Grants Skill: Level # Combat Frenzy
s:requiem_ammo	Grants Skill: Level # Compose Requiem
s:trap_lightning_beam	Grants Skill: Level # Conduit
s:consecrate	Grants Skill: Level # Consecrate
s:convalescence	Grants Skill: Level # Convalescence
s:crackling_palm	Grants Skill: Level # Crackling Palm
s:triggered_crater_from_endurance_charge	Grants Skill: Level # Crater
s:crushing_earth	Grants Skill: Level # Crushing Earth
s:crushing_fear	Grants Skill: Level # Crushing Fear
s:curtain_call	Grants Skill: Level # Curtain Call
s:poison_coating	Grants Skill: Level # DNT Poison Coating
s:dancing_mirages	Grants Skill: Level # Dancing Mirages
s:corpse_cloud s:corpse_cloud_triggered	Grants Skill: Level # Decompose
s:defiance_banner_reservation	Grants Skill: Level # Defiance Banner
s:discipline	Grants Skill: Level # Discipline
s:dread_banner_reservation	Grants Skill: Level # Dread Banner
s:elemental_conflux	Grants Skill: Level # Elemental Conflux
s:triggered_elemental_discharge_on_consume_ignite	Grants Skill: Level # Elemental Discharge
s:elemental_invocation	Grants Skill: Level # Elemental Invocation
s:unique_dusk_vigil_triggered_blazing_cluster	Grants Skill: Level # Ember Fusillade
s:empowered_medallion	Grants Skill: Level # Empower Medallion
s:enduring_legacy_reservation	Grants Skill: Level # Enduring Legacy
s:enervating_nova	Grants Skill: Level # Enervating Nova
s:eternal_rage	Grants Skill: Level # Eternal Rage
s:eternal_screams	Grants Skill: Level # Eternal Screams
s:fangs_of_agnar	Grants Skill: Level # Fangs of Agnar
s:feast_of_flesh	Grants Skill: Level # Feast of Flesh
s:blood_harvest_reservation	Grants Skill: Level # Feasting Blade
s:feral_invocation	Grants Skill: Level # Feral Invocation
s:fireball	Grants Skill: Level # Fireball
s:firebolt	Grants Skill: Level # Firebolt
s:flamewalker	Grants Skill: Level # Flamewalker
s:triggered_flesh_chunks_on_kill	Grants Skill: Level # Flesh Chunks
s:freezing_shards	Grants Skill: Level # Freezing Shards
s:frostflame_reservation	Grants Skill: Level # Frostflame
s:fulmination	Grants Skill: Level # Fulmination
s:fungal_terrain	Grants Skill: Level # Fungal Terrain
s:future_past	Grants Skill: Level # Future-Past
s:galvanic_field	Grants Skill: Level # Galvanic Field
s:gemini_surge	Grants Skill: Level # Gemini Surge
s:geyser	Grants Skill: Level # Geyser
s:ghost_dance	Grants Skill: Level # Ghost Dance
s:engulfed_in_darkness	Grants Skill: Level # Grasp of Darkness
s:grim_bargain	Grants Skill: Level # Grim Bargain
s:guillotine_drop	Grants Skill: Level # Guillotine
s:harbinger_of_madness	Grants Skill: Level # Harbinger of Madness
s:heart_of_ice	Grants Skill: Level # Heart of Ice
s:herald_of_ash	Grants Skill: Level # Herald of Ash
s:herald_of_blood	Grants Skill: Level # Herald of Blood
s:herald_of_ice	Grants Skill: Level # Herald of Ice
s:herald_of_plague	Grants Skill: Level # Herald of Plague
s:herald_of_thunder	Grants Skill: Level # Herald of Thunder
s:atziri_herald	Grants Skill: Level # Herald of the Royal Queen
s:his_foul_emergence	Grants Skill: Level # His Foul Emergence
s:grave_command	Grants Skill: Level # His Grave Command
s:scattering_calamity	Grants Skill: Level # His Scattering Calamity
s:vile_disruption	Grants Skill: Level # His Vile Intrusion
s:his_winnowing_flame	Grants Skill: Level # His Winnowing Flame
s:holyflame_link	Grants Skill: Level # Holyflame Link
s:triggered_ice_fragments_attack_on_hit	Grants Skill: Level # Ice Fragments
s:icestorm	Grants Skill: Level # Icestorm
s:idle_hands	Grants Skill: Level # Idle Hands
s:triggered_impaling_blade_on_stun	Grants Skill: Level # Impaling Blade
s:impurity	Grants Skill: Level # Impurity
s:infernal_step	Grants Skill: Level # Infernal Step
s:iron_ward	Grants Skill: Level # Iron Ward
s:jagged_edge	Grants Skill: Level # Jagged Edge
s:kinetic_overload	Grants Skill: Level # Kinetic Overload
s:life_remnants	Grants Skill: Level # Life Remnants
s:lightless_stalker	Grants Skill: Level # Lightless Stalker
s:lightning_bolt s:unique_breach_lightning_bolt	Grants Skill: Level # Lightning Bolt
s:lingering_illusion	Grants Skill: Level # Lingering Illusion
s:living_bomb_player	Grants Skill: Level # Living Bomb
s:graven_stakes_ammo	Grants Skill: Level # Load Graven Stakes
s:magma_barrier	Grants Skill: Level # Magma Barrier
s:malice	Grants Skill: Level # Malice
s:mana_drain	Grants Skill: Level # Mana Drain
s:mana_remnants	Grants Skill: Level # Mana Remnants
s:mana_tempest	Grants Skill: Level # Mana Tempest
s:bear_maul	Grants Skill: Level # Maul
s:midnight_star	Grants Skill: Level # Midnight Zenith
s:mirror_of_refraction	Grants Skill: Level # Mirror of Refraction
s:summon_mist_raven	Grants Skill: Level # Mist Raven
s:molten_crash	Grants Skill: Level # Molten Crash
s:triggered_molten_shower	Grants Skill: Level # Molten Shower
s:triggered_empowered_moonbeam_from_power_charge	Grants Skill: Level # Moonbeam
s:triggered_mountains_wake	Grants Skill: Level # Mountain's Wake
s:oaksworn_flame	Grants Skill: Level # Oaksworn Flame
s:overwhelming_presence	Grants Skill: Level # Overwhelming Presence
s:parry	Grants Skill: Level # Parry
s:perfect_draw	Grants Skill: Level # Perfect Draw
s:perfect_squall	Grants Skill: Level # Perfect Squall
s:phantasmal_arrow	Grants Skill: Level # Phantasmal Arrow
s:pinnacle_of_power	Grants Skill: Level # Pinnacle of Power
s:plague_bearer	Grants Skill: Level # Plague Bearer
s:triggered_toxic_pustule_on_poison	Grants Skill: Level # Poison Pustule
s:power_leylines	Grants Skill: Level # Power Leylines
s:power_siphon	Grants Skill: Level # Power Siphon
s:mirage_archer	Grants Skill: Level # Projected Mirage
s:purity_of_fire	Grants Skill: Level # Purity of Fire
s:purity_of_ice	Grants Skill: Level # Purity of Ice
s:purity_of_lightning	Grants Skill: Level # Purity of Lightning
s:radiance	Grants Skill: Level # Radiance
s:raging_spirits	Grants Skill: Level # Raging Spirits
s:raise_husk	Grants Skill: Level # Raise Husk
s:shield_block	Grants Skill: Level # Raise Shield
s:ravenous_swarm	Grants Skill: Level # Ravenous Swarm
s:reap	Grants Skill: Level # Reap
s:reapers_invocation	Grants Skill: Level # Reaper's Invocation
s:release_toxins	Grants Skill: Level # Release Toxins
s:rend	Grants Skill: Level # Rend
s:summon_rhoa_mount	Grants Skill: Level # Rhoa Mount
s:righteous_descent	Grants Skill: Level # Righteous Descent
s:sigil_of_life	Grants Skill: Level # Rite of Restoration
s:runic_tempering	Grants Skill: Level # Runic Tempering
s:sacrifice	Grants Skill: Level # Sacrifice
s:sand_blink	Grants Skill: Level # Sand Blink
s:sanguine_revelry	Grants Skill: Level # Sanguine Revelry
s:savage_fury	Grants Skill: Level # Savage Fury
s:scavenged_plating	Grants Skill: Level # Scavenged Plating
s:parts_scavenger	Grants Skill: Level # Scrap Collector
s:seething_metal	Grants Skill: Level # Seething Metal
s:self_sacrifice	Grants Skill: Level # Self Sacrifice
s:serpent_bearer	Grants Skill: Level # Serpent Bearer
s:shadow_illusion	Grants Skill: Level # Shadow Illusion
s:shadowstep	Grants Skill: Level # Shadowstep
s:shard_scavenger	Grants Skill: Level # Shard Scavenger
s:shard_of_winter	Grants Skill: Level # Shard of Winter
s:shattering_spite	Grants Skill: Level # Shattering Spite
s:shred	Grants Skill: Level # Shred
s:siege_of_sands	Grants Skill: Level # Siege of Sands
s:sigil_of_power	Grants Skill: Level # Sigil of Power
s:siphon_elements	Grants Skill: Level # Siphon Elements
s:sirens_scales	Grants Skill: Level # Siren's Scales
s:summon_skeleton_warrior	Grants Skill: Level # Skeletal Warrior Minion
s:triggered_hatching_elementals_on_slam	Grants Skill: Level # Skittering Stone
s:nightfall_soaring_midnight	Grants Skill: Level # Soaring Midnight
s:solar_orb	Grants Skill: Level # Solar Orb
s:soulrend	Grants Skill: Level # Soulrend
s:unique_earthbound_triggered_spark	Grants Skill: Level # Spark
s:spellslinger_invocation	Grants Skill: Level # Spellslinger
s:summon_spiraling_conspiracy	Grants Skill: Level # Spiralling Conspiracy
s:spirit_vessel_companion	Grants Skill: Level # Spirit Vessel
s:summon_spirit_of_ngamahu	Grants Skill: Level # Spirits of Ngamahu
s:spirits_of_solerai	Grants Skill: Level # Spirits of Solerai
s:starborn_onslaught	Grants Skill: Level # Starborn Onslaught
s:stone_ward	Grants Skill: Level # Stone Ward
s:byrnabas_tornado_cold s:byrnabas_tornado_lightning	Grants Skill: Level # Storm Caster
s:stormhunt	Grants Skill: Level # Stormhunt
s:suspend_in_time	Grants Skill: Level # Suspend in Time
s:tasalios_charge	Grants Skill: Level # Tasalio's Charge
s:tear_through_reality	Grants Skill: Level # Tear Through Reality
s:the_stars_answer	Grants Skill: Level # The Stars Answer
s:cast_lightning_spell_on_hit	Grants Skill: Level # Thundergod's Wrath
s:triggered_thunderous_impact	Grants Skill: Level # Thunderous Impact
s:time_of_need	Grants Skill: Level # Time of Need
s:trail_of_caltrops	Grants Skill: Level # Trail of Caltrops
s:transience	Grants Skill: Level # Transience
s:trinity	Grants Skill: Level # Trinity
s:unleash	Grants Skill: Level # Unleash
s:abyssal_living_bomb	Grants Skill: Level # Untether
s:valakos_charge	Grants Skill: Level # Valako's Charge
s:volatile_dead	Grants Skill: Level # Volatile Dead
s:war_banner_reservation	Grants Skill: Level # War Banner
s:warmth	Grants Skill: Level # Warmth
s:werewolf_pack	Grants Skill: Level # Werewolf Pack
s:ancient_gifts	Grants Skill: Level # Wildwood's Gifts
s:wind_dancer	Grants Skill: Level # Wind Dancer
s:withering_presence	Grants Skill: Level # Withering Presence
s:wolf_pack	Grants Skill: Level # Wolf Pack
ef:1523029617	Grants Skill: Purity of Fire
ef:2759282717	Grants Skill: Purity of Ice
ef:3215540405	Grants Skill: Purity of Lightning
ef:1927418181	Grants Skill: Sigil of Power
ef:1610325947	Grants Skill: Spellslinger
ef:4154227677	Grants Skill: Unleash
ef:3201613524	Grants Skill: Withering Presence
e:3332968253	Grants Wildwood Empowerment Bonuses based on your Charms
e:280890192	Grants a Frenzy Charge on use
e:2566921799	Grants a Power Charge on use
e:3742268652	Grants effect of Dreaming Gloom Shrine
e:234657505	Grants effect of Guided Freezing Shrine
e:3917429943	Grants effect of Guided Meteoric Shrine
e:2800412928	Grants effect of Guided Tempest Shrine
e:1509210032	Grants up to your maximum Rage on use
defi:1980802737	Grenade Skills Fire an additional Projectile
defi:2250681686	Grenade Skills have +# Cooldown Use
der:538981065	Grenades have #% chance to activate a second time
ei:1416292992 e:2582079000	Has # Charm Slot
e:1955786041	Has # to # Physical damage, # to # per Boss's Face Broken
i:4077843608	Has 1 Socket
e:1538237135	Has No Spirit
i:1050883682	Has no Accuracy Penalty from Range
e:2739148464	Has no Attribute Requirements
def:3459470913	Hazards have #% Surpassing Chance to Rearm
e:3831171903|18	Heartstopper
e:668076381	Heavy Stuns Enemies that are on Full Life
e:2239359438	Heavy Stuns targets with Opening Blows
def:21071013	Herald Skills deal #% increased Damage
e:3787436548	Historic
er:973826230	Hits Daze enemies that are on full life
e:1181142821	Hits against you Break Armour equal to #% of Physical Damage
e:3923947492	Hits against you have #% increased Critical Hit Chance while you are Chilled
cdefir:3855016469	Hits against you have #% reduced Critical Damage Bonus
e:701923421	Hits against you have #% reduced Critical Damage Bonus per Socket filled
r:1800433827	Hits against you have no Critical Damage Bonus while on Consecrated Ground
e:1390227996	Hits from your Sand Disks inflict # Wind Blade
e:2839577586	Hits have #% chance to ignore Enemy Monster Physical Damage Reduction
i:3421276212	Hits have #% chance to refresh Bleeding Duration
e:3593401321	Hits have #% chance to treat Enemy Monster Elemental Resistance values as inverted
de:4270096386	Hits have #% increased Critical Hit Chance against you
e:3305101652	Hits that Freeze targets always inflict Bleeding
e:3882978883	Hits treat Frozen Enemy Monster Elemental Resistance values as inverted
e:1549929584	Hits which inflict Wind Blades on Unique targets inflict # Wind Blade
e:2459521163	Hits with Empowered Attacks Impale
e:3386654651	Hits with this Weapon Impale
e:2380815789	Hits with this Weapon Impale Frozen Enemies
de:1740229525	Hits with this Weapon Penetrate #% Cold Resistance
e:4154621190	Hits with this Weapon Penetrate #% Cold Resistance against Frozen Enemies
de:3398283493	Hits with this Weapon Penetrate #% Fire Resistance
de:2387539034	Hits with this Weapon Penetrate #% Lightning Resistance
e:157422034	Hits with this Weapon always Ignite targets that are on Full Life
e:1893592604	Hits with this Weapon have # to # Added Cold Damage per Player Level
e:1867725690	Hits with this Weapon have #% chance to Trigger Molten Shower per 25 Strength
e:2558253923	Hits with this Weapon have Culling Strike against Bleeding Enemies
e:1508661598	Hits with this Weapon have no Critical Damage Bonus
e:2526112819	Hits with this Weapon inflict # Gruelling Madness
e:189682386	Hits with this weapon Penetrate infinite Cold Resistance of Chilled monsters
e:3013347982	Hits with this weapon Penetrate infinite Lightning Resistance of Shocked monsters
e:3000747923	Hits with this weapon do not count towards the number of Hits Bells take to destroy
er:2036307261	Hits with this weapon have # to # Added Physical Damage per 1% Block Chance
e:1593330890	Hits with this weapon have # to # Added Physical Damage per 10 Spirit
e:3831171903|27	Hollow Palm Technique
e:3444701933	Hulking Form
e:740421489	Ice Crystals have #% increased maximum Life per 5% Cold Resistance you have
e:2371108370	If Map was not previously Irradiated, completing Map adds Irradiation instead
r:2211478554	If you would gain a Frenzy Charge, Allies in your Presence gain that Charge instead
r:4226127445	If you would gain a Power Charge, Allies in your Presence gain that Charge instead
r:1881314095	If you would gain an Endurance Charge, Allies in your Presence gain that Charge instead
e:983582600	Ignite you inflict deals Chaos Damage instead of Fire Damage
e:2619717864	Ignites inflicted with this Weapon Spread to other Enemies that stay within 2 metres for 0.5 seconds
ei:2443492284	Ignites you inflict deal Damage #% faster
e:1854619184	Ignites you inflict deal Damage #% faster per Ignite you have inflicted Recently, up to a maximum of 200%
e:2799651041	Ignites you inflict on Blinded targets deal Damage #% faster
ei:3314057862	Ignites you inflict spread to other Enemies that stay within 1.5 metres for 0.5 seconds
e:177874018	Ignore Strength Requirements of main hand Weapon
ei:1311723478	Ignore all Movement Penalties from Armour
e:4238331303	Immobilise enemies at #% buildup instead of 100%
ef:3510243006	Immune to Chill
i:116621037	Immune to Curses
n:3429557654	Immune to Maim
ef:2852392113	Impales # time on Hit with Slam Skills
i:1978912280	Impales inflicted with this Weapon are Electrified
i:374638744	Impaling Hits with this Weapon Impale # time
e:1482706356	Inactive Ammunition Skills Overload a bolt every second
e:3881997959	Increases Movement Speed by 25%, plus 1% per # Evasion Rating, up to a maximum of 75% Other Modifiers to Movement Speed except for Sprinting do not apply
ce:895564377	Increases and Reductions to Cold and Fire Damage in Radius are transformed to apply to Lightning Damage
ce:1400313697	Increases and Reductions to Cold and Lightning Damage in Radius are transformed to apply to Fire Damage
cef:3368921525	Increases and Reductions to Fire and Lightning Damage in Radius are transformed to apply to Cold Damage
r:3570773271	Increases and Reductions to Life Regeneration Rate also apply to Mana Regeneration Rate
e:1138742368	Increases and Reductions to Light Radius also apply to Area of Effect at #% of their value
e:2614054500	Increases and Reductions to Light Radius also apply to Ignite Magnitude
e:3407300125	Increases and Reductions to Mana Regeneration Rate also apply to Energy Shield Recharge Rate
er:2293111154	Increases and Reductions to Minion Attack Speed also affect you
e:1631928082	Increases and Reductions to Minion Damage also affect you
r:4282982513	Increases and Reductions to Movement Speed also apply to Energy Shield Recharge Rate
de:414821772	Increases and Reductions to Projectile Speed also apply to Damage with Bows
e:3811649872	Increases and Reductions to Spell damage also apply to Attacks
e:3831171903|34	Indomitable Will
e:3434405819	Inevitable Attack Critical Hits
e:1076031760	Infinite Parry Range
e:2850904452	Inflict # Critical Weakness on Enemies within 3 metres of Shades you create
ei:2646093132	Inflict Abyssal Wasting on Hit
cdef:971590056	Inflict Anaemia on Hit, increasing additional Life Loss from Corrupted Blood by #%
e:3005701891	Inflict Cold Exposure on Hit
e:3314536008	Inflict Cold Exposure on Igniting an Enemy
e:964605491	Inflict Corrupted Blood equal to #% of your maximum Life when you Block
e:533542952	Inflict Elemental Exposure on Hit
cef:2951965588	Inflict Elemental Exposure on Hit while you have a Ruby and an Emerald socketed in your tree
e:223138829	Inflict Elemental Exposure to enemies 3 metres in front of you for 4 seconds, every 0.25 seconds while Raised
e:1538879632	Inflict Fire Exposure on Shocking an Enemy
ef:2976823491	Inflict Haunted for # second on Blinding an enemy
e:2665488635	Inflict Lightning Exposure on Critical Hit
e:433306972	Inflict Sundered Armour on Knocking back enemies with Fully Broken Armour
er:2091621414	Inflicts Bleeding on Hit
ef:4272554393	Inflicts Corrupted Blood equal to #% of Physical Hit Damage
e:359380213	Inflicts Elemental Exposure when this Weapon Fully Breaks Armour
e:1095321948	Inflicts Molten Gold on Hit if you have Heavy Stunned a target in the past 10 seconds
e:774222208	Inflicts Runefather's Challenge on enemies # metres in front of you when Raised, no more than once every 2 seconds
e:2918129907	Inflicts a random Curse on you when your Totems die, ignoring Curse limit
def:3987691524	Inherent Rage loss starts 1 second later
e:1526933524	Instant Recovery
e:2053574682	Insufficient Mana doesn't prevent your Sword Skills
er:3703496511	Intimidate Enemies on Block for # second
i:2163604775	Intimidate enemies when they Hit you
de:2880392358	Invocated Spells deal #% increased Damage
de:3710790978	Invocated Spells deal #% more Damage
de:3711973554	Invocated Spells have #% chance to consume half as much Energy
cde:1615901249	Invocated skills have #% increased Maximum Energy
e:3528245713	Iron Grip
er:326965591 e:3831171903|21	Iron Reflexes
e:281311123	Iron Will
e:281201999	Knockback direction is reversed
e:3739186583	Knocks Back Enemies on Hit
defn:2557965901	Leech #% of Physical Attack Damage as Life
e:1527117256	Leech #% of Physical Attack Damage as Life against Ignited Enemies
defn:707457662	Leech #% of Physical Attack Damage as Mana
def:1570501432	Leech Life #% faster
e:3389184522	Leech from Critical Hits is instant
defir:55876295	Leeches #% of Physical Damage as Life
defir:669069897	Leeches #% of Physical Damage as Mana
e:335699483	Leeches #% of maximum Life when you Cast a Spell
e:3605721598	Leeching Life from your Hits causes Allies in your Presence to also Leech the same amount of Life
e:2437476305	Left ring slot: Projectiles from Spells Fork
e:3647242059	Left ring slot: Projectiles from Spells cannot Chain
ef:264262054|1	Legacy of Amethyst
ef:264262054|2	Legacy of Basalt
ef:264262054|3	Legacy of Bismuth
ef:264262054|4	Legacy of Diamond
ef:264262054|5	Legacy of Gold
ef:264262054|6	Legacy of Granite
ef:264262054|7	Legacy of Jade
ef:264262054|8	Legacy of Quicksilver
ef:264262054|9	Legacy of Ruby
ef:264262054|10	Legacy of Sapphire
ef:264262054|11	Legacy of Silver
ef:264262054|12	Legacy of Stibnite
ef:264262054|13	Legacy of Sulphur
ef:264262054|14	Legacy of Topaz
den:1102738251	Life Flasks gain # charges per Second
e:1200347828	Life Flasks used while on Low Life apply Recovery Instantly
e:2714890129	Life Leech can Overflow maximum Life
e:4224337800	Life Leech effects are not removed when Unreserved Life is Filled
e:3314050176	Life Leech is Converted to Energy Shield Leech
e:825825364	Life Leech recovers based on your Chaos damage instead of Physical damage
e:2578739902	Life Leech recovers based on your Cold damage as well as Physical damage
e:3265772980	Life Leech recovers based on your Fire damage as well as Physical damage
e:1092555766	Life Leech recovers based on your Lightning damage as well as Physical damage
e:3971919056	Life Recharges
e:2812872407	Life Recovery from Flasks also applies to Energy Shield
e:1245896889	Life Recovery from Flasks can Overflow Maximum Life
e:720388959	Life Recovery from Flasks is instant
e:3947672598	Life Recovery from Regeneration is not applied
e:451403019	Life Recovery other than Flasks cannot Recover Life to above Low Life
e:2658030522	Life Regeneration can Overflow Maximum Life
e:632761194	Life Regeneration is applied to Energy Shield instead
e:932866937	Life and Mana Flasks can be equipped in either slot
e:1777740627	Life that would be lost by taking Damage is instead Reserved until you take no Damage to Life for # second
e:1011772129	Lightning Damage from Hits Contributes to Freeze Buildup instead of Shock Chance
ce:3121133045	Lightning Damage from Hits also Contributes to Flammability and Ignite Magnitudes
e:4224965099	Lightning Damage of Enemies Hitting you is Lucky
e:3246948616	Lightning Damage of Enemies Hitting you is Lucky during effect
e:3999959974	Lightning Resistance does not affect Lightning damage taken
e:3631920880	Lightning Resistance is unaffected by Area Penalties
e:4123841473	Lightning Skills Chain # times
e:1017648537	Lightning damage from Hits Contributes to Electrocution Buildup
e:960127487	Lightning damage from Hits does not Contribute to Shock Chance
defin:1967051901	Loads an additional bolt
e:3831171903|31	Lord of the Wilds
e:3140122343	Lose # Daresso's Dance when you take damage from a Hit
e:502237650	Lose # Endurance Charge when you take Damage from a Deflected Hit
e:1902409192	Lose # Life when you use a Skill
e:1147913864	Lose #% Life per second while you have no Runic Ward during Effect
e:555644318	Lose #% of current Runic Ward when Effect ends to gain #% of that amount as Guard for # seconds
e:1661347488	Lose #% of maximum Life per second
r:3473409233	Lose #% of maximum Life per second while Sprinting
e:1921812304	Lose #% of maximum Life per second while you have a Soul
e:2853293879	Lose all Entropic Wasting when you Perfectly Time a Skill
e:2135899247	Lose all Power Charges on reaching maximum Power Charges
e:3851480592	Lose all Rage on reaching Maximum Rage
e:1024202721	Lose all Rage when you use a Warcry to empower 1 additional Attack per # Rage Lost
e:367897259	Lose all Tailwind when Hit
e:1574835914	Losing Life causes you to gain that much Corrupted Blood
ef:3471964705	Lunar Blessing remains active in Bear and Wyvern Forms
er:2895144208	Maim on Critical Hit
i:955611304	Maintain Ready Stance when you Parry
den:2200293569	Mana Flasks gain # charges per Second
e:1839832419	Mana Flasks used while on Low Mana apply Recovery Instantly
e:3809218322	Mana Leech recovers based on Lightning Damage as well as Physical Damage
e:4100842845	Mana Recovery from Flasks can Overflow maximum Mana during Effect
r:3145796865	Mana Recovery from Regeneration is also applied to Runic Ward
e:3593063598	Mana Recovery other than Regeneration cannot Recover Mana
e:1414945937	Manifested Dancing Dervishes die when Rampage ends
e:1314787770	Map Boss has +#% chance to drop a Waystone of the current tier or higher
e:2588474575	Map Bosses are Hunted by Azmeri Spirits
e:3860150265	Map Bosses grant #% increased Experience
e:1458461453	Map Bosses have # additional Modifier
e:3517228691	Map also counts as a Desert Map
e:864099561	Map also counts as a Forest Map
e:3160511599	Map also counts as a Grass Map
e:1583884108	Map also counts as a Mountain Map
e:3755999954	Map also counts as a Swamp Map
e:3271982291	Map also counts as a Water Map
de:3490187949	Map contains # additional Abysses
e:358129101	Map contains # additional Azmeri Spirit
e:3240183538	Map contains # additional Strongboxes
ei:1640965354	Map contains #% increased number of Runic Monster Markers
e:1869653754	Map contains Caedron, the Hyena Lord and many packs of lesser beasts
e:2389318376	Map contains Chetza, the Feathered Plague and many packs of mutated wildlife
e:286272493	Map contains Gorian, the Moving Earth and many packs of their brood of vermin
e:3289135505	Map contains Karash, The Dune Dweller and many packs of arachnoids
e:1592393706	Map contains The Black Crow and many packs of bramble beasts
e:2862642443	Map contains The Crimson Wildwood
e:2331158889	Map contains The Sandstrider and many packs aquatic mutations
e:2771409108	Map contains Xilozoma, the Maw-Beast and many packs of beasts infused with the elements
e:1269385073	Map contains Zekoa, the Headcrusher and many packs of brutish quadrapeds
e:856054164	Map contains a Bloodbound Feeder
e:1070816711	Map contains an additional Abyss
e:775597083	Map contains an additional Azmeri Spirit
e:3289741000	Map contains an additional Bloodbound Rogue Exile
e:2162684861 e:395808938	Map contains an additional Essence
e:231864447	Map contains an additional Rare Chest
e:1468737867 e:3042527515	Map contains an additional Shrine
e:3040603554	Map contains an additional Strongbox
e:2839545956	Map contains an additional Summoning Circle
e:588512487	Map has # additional random Modifier
e:3049505189	Map has #% chance to contain an additional Breach
e:2890355696	Map has #% chance to contain four additional Abysses
e:2440265466	Map has #% chance to contain three additional Breaches
defn:3873704640	Map has #% increased Magic Monsters
e:4142653832	Map has #% increased Monster Rarity
e:3815617979	Map has #% increased chance to contain Azmeri Spirits
e:1825943485	Map has #% increased chance to contain Essences
e:1352729973	Map has #% increased chance to contain Rogue Exiles
e:689816330	Map has #% increased chance to contain Shrines
e:4279535856	Map has #% increased chance to contain Strongboxes
e:267210597	Map has #% increased chance to contain a Summoning Circle
defn:3793155082	Map has #% increased number of Rare Monsters
e:3550168289	Map is inhabited by # additional Rogue Exile
de:2741291867	Map is overrun by the Abyssal
def:2594634307	Mark Skills have #% increased Skill Effect Duration
def:1714971114	Mark Skills have #% increased Use Speed
i:1453687670	Mark Skills have +# to Limit
e:1173537953	Maximum # Fragile Regrowth
e:1500744699	Maximum Chance to Evade is 50%
e:2104359366	Maximum Energy Shield cannot be Converted
e:3960211755	Maximum Physical Damage Reduction is 50%
eir:275498888	Maximum Quality is #%
e:1338406168	Maximum amount of Guard is based on maximum Energy Shield instead
e:1853099731	Maximum base Critical Hit Chance for Spells is 15%
e:2889807051	Melee Hits count as Rampage Kills Rampage
e:113503923	Melee Skills have #% increased Detonation Time
defnr:4236566306	Meta Skills gain #% increased Energy
e:173471035	Meta Skills gain #% increased Energy while on Full Mana
e:1672384027	Meta Skills have #% increased Reservation Efficiency
e:3831171903|10	Mind Over Matter
cdef:195270549	Minions Break Armour equal to #% of Physical damage dealt
r:1433756169	Minions Gain #% of their Physical Damage as Extra Lightning Damage
de:2479683456	Minions Regenerate #% of maximum Life per second
def:2639966148	Minions Revive #% faster
e:3634268666	Minions Revive #% faster if all your Minions are Companions
e:4046380260	Minions cannot Die while affected by a Life Flask
e:2528874562	Minions cause #% increased Stun Buildup
defi:1589917703	Minions deal #% increased Damage
de:2337295272	Minions deal #% increased Damage if you've Hit Recently
e:4055634389	Minions deal #% increased Damage per 100 of your maximum Life
efr:3742865955	Minions deal #% increased Damage with Command Skills
e:4166288804	Minions explode on death, dealing #% of their maximum life as Physical Damage to enemies within 2 metres
de:943702197	Minions gain #% of their maximum Life as Extra maximum Energy Shield
cdef:1797815732	Minions have #% Surpassing chance to fire an additional Projectile
def:3119612865	Minions have #% additional Physical Damage Reduction
e:1486714289	Minions have #% chance to inflict Gruelling Madness on Hit
def:3811191316	Minions have #% increased Area of Effect
defr:3091578504	Minions have #% increased Attack and Cast Speed
cdef:1691403182	Minions have #% increased Cooldown Recovery Rate
def:1854213750	Minions have #% increased Critical Damage Bonus
def:491450213	Minions have #% increased Critical Hit Chance
e:4239475342	Minions have #% increased Critical Hit Chance per 100 of your maximum Life
ef:1485480327	Minions have #% increased Immobilisation buildup
cdef:953593695	Minions have #% increased Magnitude of Damaging Ailments
ef:174664100	Minions have #% increased Movement Speed
cdef:73032170	Minions have #% increased Skill Speed with Command Skills
defr:770672621	Minions have #% increased maximum Life
defr:3837707023	Minions have #% to Chaos Resistance
def:1423639565	Minions have #% to all Elemental Resistances
e:3893509584	Minions have Unholy Might
r:540694930	Minions in your Presence have Onslaught while you are on Low Runic Ward
r:889552744	Minions take #% of Physical Damage as Lightning Damage
e:3045072899	Minions' Resistances are equal to yours
cdef:3249412463	Minions' Strikes have Melee Splash
e:3679696791	Modifiers to Maximum Block Chance instead apply to Maximum Resistances
e:3201111383	Modifiers to Stun Buildup apply to Freeze Buildup instead for Parry
e:2473123772	Modifiers which make Ignite deal damage faster also affect how quickly it Spreads
def:1898978455	Monster Damage Penetrates #% Elemental Resistances
e:1138708335	Monster Damage penetrates #% of Cold Resistance
e:3588388638	Monster Damage penetrates #% of Fire Resistance
e:3093465148	Monster Damage penetrates #% of Lightning Resistance
def:3877264671	Monster have #% increased Elemental Ailment Application
def:1879340377	Monsters Break Armour equal to #% of Physical Damage dealt
e:159726667	Monsters Sacrificed at Ritual Altars in Area grant #% increased Tribute
e:159726667	Monsters Sacrificed at Ritual Altars in Map grant #% increased Tribute
def:2539290279	Monsters are Armoured
def:2570249991	Monsters are Evasive
def:2200661314	Monsters deal #% of Damage as Extra Chaos
def:211727	Monsters deal #% of Damage as Extra Cold
def:92381065	Monsters deal #% of Damage as Extra Fire
def:512071314	Monsters deal #% of Damage as Extra Lightning
de:1309819744	Monsters fire # additional Projectiles
e:3520418269	Monsters from Verisium Remnants drop #% increased Verisium
def:2887760183	Monsters gain #% of maximum Life as Extra maximum Energy Shield
def:57326096	Monsters have #% Critical Damage Bonus
def:95221307	Monsters have #% chance to Poison on Hit
def:2506820610	Monsters have #% chance to inflict Bleeding on Hit
def:3222482040	Monsters have #% chance to steal Power, Frenzy and Endurance charges on Hit
def:1588049749	Monsters have #% increased Accuracy Rating
def:1994551050	Monsters have #% increased Ailment Threshold
e:1708461270	Monsters have #% increased Area of Effect
e:3906866585	Monsters have #% increased Armour, Evasion and Energy Shield
def:3909654181	Monsters have #% increased Attack, Cast and Movement Speed
def:2753083623	Monsters have #% increased Critical Hit Chance
e:2065500219	Monsters have #% increased Effectiveness
def:3998863698	Monsters have #% increased Freeze Buildup
def:1984618452	Monsters have #% increased Shock Chance
def:115425161	Monsters have #% increased Stun Buildup
def:4101943684	Monsters have #% increased Stun Threshold
de:1751584857	Monsters inflict # Grasping Vine on Hit
def:2508044078	Monsters inflict #% increased Flammability Magnitude
def:337935900	Monsters take #% reduced Extra Damage from Critical Hits
e:4112450013	Moving while Bleeding doesn't cause you to take extra damage
de:1266185101	Natural Rare Monsters in Area Eat the Souls of slain Monsters in their Presence
de:1168851547	Natural Rare Monsters in Area have # extra Abyssal Modifier
e:3831171903|12	Necromantic Talisman
e:4163076972	No Inherent loss of Rage
e:3464644319	No Inherent loss of Rage during effect
e:1057926091	No Mana Recovery
e:585231074	No Movement Speed Penalty from Blocking Skills
e:1027889455	Non-Channelling Skills deal #% increased Spell Damage per 100 maximum Life
e:3843734793	Non-Channelling Skills deal #% increased Spell Damage per 100 maximum Mana
e:170426423	Non-Channelling Skills have #% increased Spell Critical Hit Chance per 100 maximum Life
e:1367999357	Non-Channelling Skills have #% increased Spell Critical Hit Chance per 100 maximum Mana
e:2095463804	Non-Channelling Spells Gain #% of Damage as extra Fire damage for each 100 current Mana you have
e:1920747151	Non-Channelling Spells cost an additional #% of your maximum Life
e:772107001	Non-Channelling Spells cost an additional #% of your maximum Mana
e:4245905059	Non-Channelling Spells have #% increased Magnitude of Ailments per 100 maximum Life
cdef:1846980580	Notable Passive Skills in Radius also grant # to Maximum Rage
e:3991877392	Notable Passive Skills in Radius also grant # to Spirit
def:4145229342	Notable Passive Skills in Radius also grant #% Surpassing Chance to create an additional Fissure
def:1800303440	Notable Passive Skills in Radius also grant #% Surpassing chance to Pierce a target
def:3121643068	Notable Passive Skills in Radius also grant #% Surpassing chance to extract an additional Impale
ef:4225700219	Notable Passive Skills in Radius also grant #% chance to gain Volatility on Kill
def:3394832998	Notable Passive Skills in Radius also grant #% faster start of Energy Shield Recharge
cdef:3391917254	Notable Passive Skills in Radius also grant #% increased Area of Effect
def:3859848445	Notable Passive Skills in Radius also grant #% increased Area of Effect of Curses
def:504915064	Notable Passive Skills in Radius also grant #% increased Armour Break Duration
def:3429148113	Notable Passive Skills in Radius also grant #% increased Armour, Evasion and Energy Shield from Equipped Shield
cdef:2822644689	Notable Passive Skills in Radius also grant #% increased Attack Speed
def:3641543553	Notable Passive Skills in Radius also grant #% increased Attack Speed with Bows
def:715957346	Notable Passive Skills in Radius also grant #% increased Attack Speed with Crossbows
def:111835965	Notable Passive Skills in Radius also grant #% increased Attack Speed with Quarterstaves
def:1266413530	Notable Passive Skills in Radius also grant #% increased Attack Speed with Spears
def:1505023559	Notable Passive Skills in Radius also grant #% increased Bleeding Duration
def:2912416697	Notable Passive Skills in Radius also grant #% increased Blind Effect
def:3821543413	Notable Passive Skills in Radius also grant #% increased Block chance
cdef:1022759479	Notable Passive Skills in Radius also grant #% increased Cast Speed
def:2320654813	Notable Passive Skills in Radius also grant #% increased Charm Charges gained
def:61644361	Notable Passive Skills in Radius also grant #% increased Chill Duration on Enemies
cdef:2149603090	Notable Passive Skills in Radius also grant #% increased Cooldown Recovery Rate
def:93265040	Notable Passive Skills in Radius also grant #% increased Cooldown Recovery Rate for throwing Traps
cdef:2359002191	Notable Passive Skills in Radius also grant #% increased Critical Damage Bonus
cdef:1352561456	Notable Passive Skills in Radius also grant #% increased Critical Damage Bonus for Attack Damage
def:138421180	Notable Passive Skills in Radius also grant #% increased Critical Damage Bonus with Spears
def:2077117738	Notable Passive Skills in Radius also grant #% increased Critical Hit Chance
cdef:3865605585	Notable Passive Skills in Radius also grant #% increased Critical Hit Chance for Attacks
cdef:2704905000	Notable Passive Skills in Radius also grant #% increased Critical Hit Chance for Spells
cdef:2466785537	Notable Passive Skills in Radius also grant #% increased Critical Spell Damage Bonus
def:3856744003	Notable Passive Skills in Radius also grant #% increased Crossbow Reload speed
def:2770044702	Notable Passive Skills in Radius also grant #% increased Curse Magnitudes
e:2717786748	Notable Passive Skills in Radius also grant #% increased Dexterity
def:2272980012	Notable Passive Skills in Radius also grant #% increased Duration of Damaging Ailments on Enemies
def:1323216174	Notable Passive Skills in Radius also grant #% increased Duration of Ignite, Shock and Chill on Enemies
def:179541474	Notable Passive Skills in Radius also grant #% increased Effect of your Mark Skills
def:3419203492	Notable Passive Skills in Radius also grant #% increased Energy Shield from Equipped Focus
def:2066964205	Notable Passive Skills in Radius also grant #% increased Flask Charges gained
def:1087531620	Notable Passive Skills in Radius also grant #% increased Freeze Buildup
def:127081978	Notable Passive Skills in Radius also grant #% increased Freeze Buildup with Quarterstaves
de:2783157569	Notable Passive Skills in Radius also grant #% increased Global Armour, Evasion and Energy Shield
def:2907381231	Notable Passive Skills in Radius also grant #% increased Glory generation for Banner Skills
def:253641217	Notable Passive Skills in Radius also grant #% increased Ignite Magnitude
e:40618390	Notable Passive Skills in Radius also grant #% increased Intelligence
def:2976476845	Notable Passive Skills in Radius also grant #% increased Knockback Distance
def:942519401	Notable Passive Skills in Radius also grant #% increased Life Flask Charges gained
cdef:1185341308	Notable Passive Skills in Radius also grant #% increased Life Regeneration rate
cdef:1321104829	Notable Passive Skills in Radius also grant #% increased Magnitude of Ailments you inflict
def:391602279	Notable Passive Skills in Radius also grant #% increased Magnitude of Bleeding you inflict
def:4092130601	Notable Passive Skills in Radius also grant #% increased Magnitude of Damaging Ailments you inflict with Critical Hits
def:462424929	Notable Passive Skills in Radius also grant #% increased Magnitude of Poison you inflict
def:1166140625	Notable Passive Skills in Radius also grant #% increased Magnitude of Shock you inflict
de:4257790560	Notable Passive Skills in Radius also grant #% increased Mana Cost Efficiency
def:3171212276	Notable Passive Skills in Radius also grant #% increased Mana Flask Charges gained
cdef:844449513	Notable Passive Skills in Radius also grant #% increased Movement Speed
def:1514844108	Notable Passive Skills in Radius also grant #% increased Parried Debuff Duration
def:1944020877	Notable Passive Skills in Radius also grant #% increased Pin Buildup
def:221701169	Notable Passive Skills in Radius also grant #% increased Poison Duration
def:4032352472	Notable Passive Skills in Radius also grant #% increased Presence Area of Effect
def:1777421941	Notable Passive Skills in Radius also grant #% increased Projectile Speed
def:4260011184	Notable Passive Skills in Radius also grant #% increased Sand Disk Travel Distance
cdef:3113764475	Notable Passive Skills in Radius also grant #% increased Skill Effect Duration
def:3579898587	Notable Passive Skills in Radius also grant #% increased Skill Speed while Shapeshifted
def:2580617872	Notable Passive Skills in Radius also grant #% increased Slowing Potency of Debuffs on You
e:1842384813	Notable Passive Skills in Radius also grant #% increased Strength
def:4173554949	Notable Passive Skills in Radius also grant #% increased Stun Buildup
def:2392824305	Notable Passive Skills in Radius also grant #% increased Stun Buildup with Maces
def:1495814176	Notable Passive Skills in Radius also grant #% increased Stun Threshold while Parrying
e:2675129731	Notable Passive Skills in Radius also grant #% increased Warcry Buff Effect
def:2056107438	Notable Passive Skills in Radius also grant #% increased Warcry Cooldown Recovery Rate
def:3936121440	Notable Passive Skills in Radius also grant #% increased Withered Magnitude
def:4180952808	Notable Passive Skills in Radius also grant #% increased bonuses gained from Equipped Quiver
def:412709880	Notable Passive Skills in Radius also grant #% increased chance to inflict Ailments
de:160888068	Notable Passive Skills in Radius also grant #% increased maximum Life
de:2589572664	Notable Passive Skills in Radius also grant #% increased maximum Mana
def:2709646369	Notable Passive Skills in Radius also grant #% of Damage is taken from Mana before Life
def:3669820740	Notable Passive Skills in Radius also grant #% of Damage taken Recouped as Life
de:85367160	Notable Passive Skills in Radius also grant #% of Damage taken Recouped as Mana
cdef:3386297724	Notable Passive Skills in Radius also grant #% of Skill Mana Costs Converted to Life Costs
cef:248192092	Notable Passive Skills in Radius also grant #% to Chaos Resistance
cef:3946450303	Notable Passive Skills in Radius also grant #% to Cold Resistance
ce:2670212285	Notable Passive Skills in Radius also grant #% to Fire Resistance
ce:1687542781	Notable Passive Skills in Radius also grant #% to Lightning Resistance
e:1731760476	Notable Passive Skills in Radius also grant #% to Maximum Chaos Resistance
e:1862508014	Notable Passive Skills in Radius also grant #% to Maximum Cold Resistance
e:4151994709	Notable Passive Skills in Radius also grant #% to Maximum Fire Resistance
e:2217513089	Notable Passive Skills in Radius also grant #% to Maximum Lightning Resistance
ef:3243034867	Notable Passive Skills in Radius also grant Aura Skills have #% increased Magnitudes
de:1034611536	Notable Passive Skills in Radius also grant Charms gain # charge per Second
def:3173882956	Notable Passive Skills in Radius also grant Damaging Ailments deal damage #% faster
def:2256120736	Notable Passive Skills in Radius also grant Debuffs on you expire #% faster
cdef:2969557004	Notable Passive Skills in Radius also grant Gain # Rage on Melee Hit
def:2131720304	Notable Passive Skills in Radius also grant Gain # Rage when Hit by an Enemy
e:2603051299	Notable Passive Skills in Radius also grant Gain #% of Damage as Extra Chaos Damage
e:833138896	Notable Passive Skills in Radius also grant Gain #% of Damage as Extra Cold Damage
e:338620903	Notable Passive Skills in Radius also grant Gain #% of Damage as Extra Fire Damage
e:852470634	Notable Passive Skills in Radius also grant Gain #% of Damage as Extra Lightning Damage
def:3326644072	Notable Passive Skills in Radius also grant Hazards have #% Surpassing Chance to Rearm
de:2135541924	Notable Passive Skills in Radius also grant Hits have #% increased Critical Hit Chance against you
de:1148433552	Notable Passive Skills in Radius also grant Life Flasks gain # charges per Second
de:3939216292	Notable Passive Skills in Radius also grant Mana Flasks gain # charges per Second
def:2849546516	Notable Passive Skills in Radius also grant Meta Skills gain #% increased Energy
def:2534359663	Notable Passive Skills in Radius also grant Minions have #% increased Area of Effect
def:3106718406	Notable Passive Skills in Radius also grant Minions have #% increased Attack and Cast Speed
def:593241812	Notable Passive Skills in Radius also grant Minions have #% increased Critical Damage Bonus
def:3628935286	Notable Passive Skills in Radius also grant Minions have #% increased Critical Hit Chance
def:2374711847	Notable Passive Skills in Radius also grant Offering Skills have #% increased Duration
def:4258720395	Notable Passive Skills in Radius also grant Projectiles have #% chance for an additional Projectile when Forking
def:2334956771	Notable Passive Skills in Radius also grant Projectiles have #% chance to Chain an additional time from terrain
cdef:2726713579	Notable Passive Skills in Radius also grant Recover #% of maximum Life on Kill
cdef:525523040	Notable Passive Skills in Radius also grant Recover #% of maximum Mana on Kill
de:3566150527	Notable Passive Skills in Radius also grant Regenerate #% of maximum Life per second
def:2087242495	Notable Passive Skills in Radius also grant Sand Disks have #% increased Area of Effect
e:3831171903|19	Oasis
er:3430033313	Off-hand Hits inflict Runefather's Challenge
cdefi:3191479793	Offering Skills have #% increased Buff effect
def:2957407601	Offering Skills have #% increased Duration
def:3787460122	Offerings have #% increased Maximum Life
cef:4215035940	On Corruption, Item gains two Enchantments
e:2606784727	On Freezing Enemies create Chilled Ground
r:2616640048	On Hitting an enemy, gains maximum added Cold damage equal to the enemy's Power for 20 seconds, up to a total of #
er:3538915253	On Hitting an enemy, gains maximum added Lightning damage equal to the enemy's Power for 20 seconds, up to a total of #
e:517280174	On Killing a Rare monster, a random Linked Minion gains its Modifiers for # seconds
e:259470957	On-Kill Effects happen twice
r:1480688478	One of your Persistent Minions revives when an Offering expires
e:326412910	Only Runes can be Socketed in this item
e:250458861	Only Soul Cores can be Socketed in this item
e:3642528642|6	Only affects Passives in Large Ring
e:3642528642|8	Only affects Passives in Massive Ring
e:3642528642|4	Only affects Passives in Medium Ring
e:3642528642|5	Only affects Passives in Medium-Large Ring
e:3642528642|3	Only affects Passives in Medium-Small Ring
e:3642528642|2	Only affects Passives in Small Ring
e:3642528642|7	Only affects Passives in Very Large Ring
e:3642528642|1	Only affects Passives in Very Small Ring
e:1520059289	Onslaught
ef:2352969338	Opening Blows Leech #% of Physical Attack Damage as Life
r:3177172878	Other Idols socketed in this item gain the benefits of their Bonded modifiers
e:4174155542	Packleader
e:3831171903|7 er:98977150	Pain Attunement
eir:1156833964	Parried Debuff lasts for an additional # second
e:3488640354	Parried enemies take more Spell Damage instead of more Attack Damage
i:2427429583	Parried lasts for an additional # second
e:2104138899	Parrying applies # Stack of Critical Weakness
e:4077035099	Passives in Radius can be Allocated without being connected to your tree
e:2422708892|45202	Passives in Radius of Ancestral Bond can be Allocated without being connected to your tree
e:2422708892|55208	Passives in Radius of Arcane Archery can be Allocated without being connected to your tree
e:2422708892|18684	Passives in Radius of Avatar of Fire can be Allocated without being connected to your tree
e:2422708892|42680	Passives in Radius of Blackflame Covenant can be Allocated without being connected to your tree
e:2422708892|51749	Passives in Radius of Blood Magic can be Allocated without being connected to your tree
e:2422708892|56605	Passives in Radius of Bulwark can be Allocated without being connected to your tree
e:2422708892|56349	Passives in Radius of Chaos Inoculation can be Allocated without being connected to your tree
e:2422708892|33979	Passives in Radius of Conduit can be Allocated without being connected to your tree
e:2422708892|9085	Passives in Radius of Crimson Assault can be Allocated without being connected to your tree
e:2422708892|57513	Passives in Radius of Eldritch Battery can be Allocated without being connected to your tree
e:2422708892|46742	Passives in Radius of Elemental Equilibrium can be Allocated without being connected to your tree
e:2422708892|14793	Passives in Radius of Embrace the Night can be Allocated without being connected to your tree
e:2422708892|33255	Passives in Radius of Emergency Aid can be Allocated without being connected to your tree
e:2422708892|33404	Passives in Radius of Eternal Youth can be Allocated without being connected to your tree
e:2422708892|32349	Passives in Radius of Giant's Blood can be Allocated without being connected to your tree
e:2422708892|19288	Passives in Radius of Glancing Blows can be Allocated without being connected to your tree
e:2422708892|34497	Passives in Radius of Heartstopper can be Allocated without being connected to your tree
e:2422708892|64601	Passives in Radius of Hollow Palm Technique can be Allocated without being connected to your tree
e:2422708892|16498	Passives in Radius of Indomitable Will can be Allocated without being connected to your tree
e:2422708892|28492	Passives in Radius of Iron Reflexes can be Allocated without being connected to your tree
e:2422708892|61942	Passives in Radius of Lord of the Wilds can be Allocated without being connected to your tree
e:2422708892|45918	Passives in Radius of Mind Over Matter can be Allocated without being connected to your tree
e:2422708892|39935	Passives in Radius of Necromantic Talisman can be Allocated without being connected to your tree
e:2422708892|25100	Passives in Radius of Oasis can be Allocated without being connected to your tree
e:2422708892|55048	Passives in Radius of Pain Attunement can be Allocated without being connected to your tree
e:2422708892|37484	Passives in Radius of Primal Hunger can be Allocated without being connected to your tree
e:2422708892|44017	Passives in Radius of Resolute Technique can be Allocated without being connected to your tree
e:2422708892|25520	Passives in Radius of Resonance can be Allocated without being connected to your tree
e:2422708892|11230	Passives in Radius of Ritual Cadence can be Allocated without being connected to your tree
e:2422708892|49547	Passives in Radius of Scarred Faith can be Allocated without being connected to your tree
e:2422708892|33420	Passives in Radius of Trarthan Ingenuity can be Allocated without being connected to your tree
e:2422708892|41861	Passives in Radius of Trusted Kinship can be Allocated without being connected to your tree
e:2422708892|14540	Passives in Radius of Unwavering Stance can be Allocated without being connected to your tree
e:2422708892|33369	Passives in Radius of Vaal Pact can be Allocated without being connected to your tree
e:2422708892|47759	Passives in Radius of Whispers of Doom can be Allocated without being connected to your tree
e:2422708892|49363	Passives in Radius of Wildsurge Incantation can be Allocated without being connected to your tree
e:2422708892|59451	Passives in Radius of Withering Disintegration can be Allocated without being connected to your tree
e:2422708892|52	Passives in Radius of Zealot's Oath can be Allocated without being connected to your tree
e:2930706364	Permanently Intimidate enemies on Block
e:2227042420	Physical Damage from Hits also Contributes to Chill Magnitude
er:3848047105	Physical Damage from Hits also Contributes to Shock Chance
eir:2041668411	Physical Damage is Pinning
e:2424163939	Physical Damage of Enemies Hitting you is Lucky
ei:3587689189	Physical Damage with Hits is Lucky
ef:860496443	Physical Spell Hits inflict Bleeding
e:905072977	Physical damage from Hits Contributes to Chill Magnitude and Freeze Buildup
e:3063814459	Pin Enemies which are Primed for Pinning
e:451088309	Pinned enemies cannot perform actions
ef:3793216008	Pinned you inflict on Rare or Unique targets can be Consumed # time before being removed
e:2746605664	Place up to your Totem Limit when placing a Ballista Totem
r:2681952497	Plants have a #% chance to immediately Overgrow when they enter your Presence for the first time
de:2408625104	Players and their Minions deal no damage for 3 out of every 10 seconds
e:558910024	Players are Cursed with Elemental Weakness
e:4103440490	Players are Cursed with Enfeeble
e:2326202293	Players are Cursed with Temporal Chains
de:436406826	Players are Marked for Death for # seconds after killing a Rare or Unique monster
def:554690751	Players are periodically Cursed with Elemental Weakness
def:2029171424	Players are periodically Cursed with Enfeeble
def:1629357380	Players are periodically Cursed with Temporal Chains
def:2549889921	Players gain #% reduced Flask Charges
def:4181072906	Players have #% less Recovery Rate of Life and Energy Shield
e:3510648768	Players have #% more Armour, Evasion and Energy Shield
def:941368244	Players have #% more Cooldown Recovery Rate
de:4274247770	Players have #% more Movement and Skill Speed for each time they've used a Skill Recently
e:1310597900	Players have #% more Recovery Rate of Life, Mana and Energy Shield
e:3119282240	Players have #% more maximum Life and Energy Shield
n:1715784068	Players in Area are #% Delirious
de:1365079333	Players steal the Eaten Souls of Slain Rare Monsters in Area
e:4021234281	Poison inflicted with this weapon is Necrotic
r:2907156609	Poisons you inflict deal Damage #% faster
e:3403424702	Possessed by Spirit Of The Bear for # seconds on use
e:3712175671	Possessed by Spirit Of The Boar
e:1685559578	Possessed by Spirit Of The Boar for # seconds on use
e:2839557359	Possessed by Spirit Of The Cat for # seconds on use
e:300107724	Possessed by Spirit Of The Owl for # seconds on use
e:3463873033	Possessed by Spirit Of The Ox for # seconds on use
e:3763491818	Possessed by Spirit Of The Primate for # seconds on use
e:3181677174	Possessed by Spirit Of The Serpent for # seconds on use
e:3685424517	Possessed by Spirit Of The Stag for # seconds on use
e:3504441212	Possessed by Spirit Of The Wolf for # seconds on use
e:1810907437	Presence Radius is doubled
deir:3552135623	Prevent #% of Damage from Deflected Hits
r:967155385	Prevent #% of Damage from Deflected Hits if you've Deflected no Hits Recently
e:3427544844	Prevent #% of Damage from Deflected Hits while you have a Magic Barrier
e:3831171903|16	Primal Hunger
cefi:1028592286	Projectile Attacks have #% chance to Chain
de:3932115504	Projectile Attacks have a #% chance to fire two additional Projectiles while moving
e:1885303552	Projectile Attacks with this weapon advance Death's Chords
e:2214228141	Projectiles Pierce all Ignited enemies
e:3464380325	Projectiles Split towards # targets
de:2825946427	Projectiles deal #% increased Damage with Hits against Enemies further than 6m
de:2468595624	Projectiles deal #% increased Damage with Hits against Enemies within 2m
e:883169830	Projectiles deal #% increased Damage with Hits for each time they have Pierced
e:1799386149	Projectiles deal #% more Hit damage to targets in the first 3.5 metres of their movement, scaling down with distance travelled to reach 0% after 7 metres
e:4097623660	Projectiles deal 0% more Hit damage to targets in the first 3.5 metres of their movement, scaling up with distance travelled to reach #% after 7 metres
e:969736502	Projectiles from Dagger Skills can Chain from any number of Bleeding targets
e:1517628125	Projectiles from Spells Chain +# times
e:1199718219	Projectiles from Spells Fork
e:3826125995	Projectiles from Spells cannot Pierce
e:3919642001	Projectiles have #% additional chance to Chain
defi:3003542304	Projectiles have #% chance for an additional Projectile when Forking
defnr:4081947835	Projectiles have #% chance to Chain an additional time from terrain
r:1549287843	Projectiles have #% chance to Fork
e:2189073790	Projectiles have #% chance to Fork if you've dealt a Melee Hit in the past eight seconds
de:2573406169	Projectiles have #% increased Critical Damage Bonus against Enemies within 2m
de:2706625504	Projectiles have #% increased Critical Hit Chance against Enemies further than 6m
e:1163615092	Projectiles have #% increased Critical Hit chance for each time they have Pierced
i:824444452	Purifies on Killing Blow
i:349309988	Rain Skills fire an additional Projectile
e:1742371845	Raise Zombie does not Consume a Corpse or Power Charge
e:3973628518	Raised Zombies are always empowered
e:2111569791	Raised Zombies have infinite Duration
i:4196525409	Rallies for #% of Weapon Damage
def:2550456553	Rare Monsters have # additional Modifier
en:3732878551	Rare Monsters have a #% Surpassing chance to have an additional Modifier
en:3732878551	Rare Monsters in Map have a #% Surpassing chance to have an additional Modifier
er:3198163869	Raven-Touched
i:3596849253	Ready Stance has #% more Movement Speed Penalty
e:2365392475	Recover # Life when Used
r:1678831767	Recover # Life when you Block
e:1120862500	Recover # Mana when Used
e:1589610893	Recover # Mana when you Kill an Enemy with a Critical Hit
ce:554145967	Recover # Runic Ward when a Charm is used
cei:1568848828	Recover # Runic Ward when you Block
de:4033618138	Recover #% of Maximum Life when you expend at least 10 Combo
de:2991045011	Recover #% of Maximum Mana when you expend at least 10 Combo
e:1990472846	Recover #% of Missing Life before being Hit by an Enemy
er:939832726	Recover #% of maximum Life for each Endurance Charge consumed
cdefr:2023107756	Recover #% of maximum Life on Kill
de:1781372024	Recover #% of maximum Life on Killing a Poisoned Enemy
r:1914815166	Recover #% of maximum Life over 2 Seconds when you use a Command Skill
e:2535713562	Recover #% of maximum Life per Poison affecting Enemies you Kill
e:207478342	Recover #% of maximum Life per maximum Rage over 4 seconds when you Warcry while at maximum Rage
e:2442647190	Recover #% of maximum Life when you Block
def:1040141381	Recover #% of maximum Life when you use a Warcry
er:1030153674	Recover #% of maximum Mana on Kill
cdef:1604736568	Recover #% of maximum Mana on Kill (Jewel)
de:4121454694	Recover #% of maximum Mana when a Charm is used
e:346374719	Recover #% of maximum Mana when you consume a Power Charge
r:3515226849	Recover #% of maximum Runic Ward when one of your Reviving Minions is Killed
e:3503117295	Recover #% of your maximum Life when an Enemy dies in your Presence
e:2456226238	Recover #% of your maximum Mana when an Enemy dies in your Presence
e:3041288981	Recover #% of your maximum Mana when you Block
e:1574714713	Recover Energy Shield equal to #% of Armour over 4 seconds when you Block
e:2716923832	Recover Life equal to #% of Mana Flask's Recovery Amount when used
e:3891350097	Recover Mana equal to #% of Life Flask's Recovery Amount when used
e:1002973905	Recover all Mana when Used
e:746505085	Reflects opposite Ring
e:1312381104	Regenerate # Life per second for every 10 Intelligence
e:2577026752	Regenerate # Life per second if you have cast a Spell Recently
e:453218056	Regenerate # Life per second per 10 Corrupted Blood removed by your Hits Recently
e:3276271783	Regenerate # Life per second per Maximum Energy Shield
e:2853314994	Regenerate # Rage per second
r:445996047	Regenerate #% of maximum Life per Second if you have used a Command Skill Recently
de:3161573445	Regenerate #% of maximum Life per Second if you've used a Life Flask in the past 10 seconds
einr:836936635	Regenerate #% of maximum Life per second
e:2201614328	Regenerate #% of maximum Life per second if you have been Hit Recently
e:302024054	Regenerate #% of maximum Life per second while Ignited
e:2002533190	Regenerate #% of maximum Life per second while Surrounded
e:3942946753	Regenerate #% of maximum Life per second while on Low Life
e:1106321864	Regenerate #% of maximum Runic Ward per second during Effect
e:469662523	Regenerate Mana equal to #% of maximum Life per second
e:3418580811|22	Remembrancing # songworthy deeds by the line of Medved Passives in radius are Conquered by the Kalguur
e:3418580811|23	Remembrancing # songworthy deeds by the line of Olroth Passives in radius are Conquered by the Kalguur
e:3418580811|21	Remembrancing # songworthy deeds by the line of Vorana Passives in radius are Conquered by the Kalguur
cdefr:3482326075	Remnants can be collected from #% further away
i:1871805225	Remnants have #% chance to have an additional Suffix Modifier
e:315717203	Remnants you create affect Allies in your Presence as well as you when collected
der:1999910726	Remnants you create have #% increased effect
e:1394184789	Remove Bleeding on you when you use a Life Flask
r:594547430	Remove a Damaging Ailment when you use a Command Skill
e:648019518	Removes #% of Life Recovered from Mana when used
e:959641748	Removes #% of Mana Recovered from Life when used
efi:3182919012	Repeatable Attacks have #% chance to Repeat an additional time
e:2306588612	Repeatable Attacks with this Bow Repeat # time if no enemies are in your Presence
e:3813829651	Repeatable Spells have #% chance to Repeat an additional time
e:2267564181	Require # additional enemies to be Surrounded
e:239702896	Requires no charge to use Cannot be used more than once per second
e:2282052746	Rerolling Favours at Ritual Altars in Area costs #% increased Tribute
e:2282052746	Rerolling Favours at Ritual Altars in Map costs #% increased Tribute
e:3831171903|6	Resolute Technique
e:3831171903|14	Resonance
e:110659965	Reveal Weaknesses against Rare and Unique enemies
e:1031644647	Revived Monsters from Ritual Altars in Area have #% increased chance to be Magic
e:3979184174	Revived Monsters from Ritual Altars in Area have #% increased chance to be Rare
e:1031644647	Revived Monsters from Ritual Altars in Map have #% increased chance to be Magic
e:3979184174	Revived Monsters from Ritual Altars in Map have #% increased chance to be Rare
e:1555918911	Right ring slot: Projectiles from Spells Chain +# times
e:2933024469	Right ring slot: Projectiles from Spells cannot Fork
e:120737942	Ritual Altars in Area allow rerolling Favours an additional time
e:120737942	Ritual Altars in Map allow rerolling Favours an additional time
e:3831171903|29	Ritual Cadence
e:4219853180	Ritual Favours in Area have #% increased chance to be Omens
e:4219853180	Ritual Favours in Map have #% increased chance to be Omens
r:103706408	Rolls only the minimum or maximum Damage value for Physical Damage
e:3108672983	Rolls only the minimum or maximum Damage value for each Damage Type
er:998711981	Runic Influx
e:2816104578	Runic Monsters are Duplicated
e:2816104578	Runic Monsters in your Maps are Duplicated
r:2579974553	Runic Ward Regeneration Rate is doubled
i:3408607858	Runic Ward recovery can Overflow maximum Runic Ward
e:76982026	Sacrifice # Life to not consume the last bolt when firing
e:613752285	Sacrifice #% of maximum Life to gain that much Energy Shield when you Cast a Spell
r:1585886916	Sacrifice #% of maximum Life to gain that much Guard when you Dodge Roll
e:3076483222|49977	Sacrifice up to 10 Chaos Orbs to receive double on Trial completion
e:3076483222|53954	Sacrifice up to 10 Gemcutter's Prisms to receive double on Trial completion
e:3076483222|8084	Sacrifice up to 10 Greater Exalted Orbs to receive double on Trial completion
e:3076483222|30874	Sacrifice up to 10 Greater Regal Orbs to receive double on Trial completion
e:3076483222|20358	Sacrifice up to 10 Orbs of Alchemy to receive double on Trial completion
e:3076483222|64921	Sacrifice up to 10 Vaal Orbs to receive double on Trial completion
e:3076483222|61382	Sacrifice up to 2 Divine Orbs to receive double on Trial completion
e:3076483222|38303	Sacrifice up to 20 Arcanist's Etchers to receive double on Trial completion
e:3076483222|4897	Sacrifice up to 20 Armourer's Scraps to receive double on Trial completion
e:3076483222|19846	Sacrifice up to 20 Artificer's Orbs to receive double on Trial completion
e:3076483222|32821	Sacrifice up to 20 Blacksmith's Whetstones to receive double on Trial completion
e:3076483222|62634	Sacrifice up to 20 Exalted Orbs to receive double on Trial completion
e:3076483222|136	Sacrifice up to 20 Glassblower's Baubles to receive double on Trial completion
e:3076483222|54496	Sacrifice up to 20 Regal Orbs to receive double on Trial completion
e:3076483222|19854	Sacrifice up to 3 Orb of Annulments to receive double on Trial completion
e:3076483222|45026	Sacrifice up to 3 Orbs of Chance to receive double on Trial completion
e:3076483222|56025	Sacrifice up to 3 Perfect Chaos Orbs to receive double on Trial completion
e:3076483222|6774	Sacrifice up to 3 Perfect Exalted Orbs to receive double on Trial completion
e:3076483222|51981	Sacrifice up to 3 Perfect Regal Orbs to receive double on Trial completion
e:3076483222|42106	Sacrifice up to 5 Greater Chaos Orbs to receive double on Trial completion
def:1876670776	Sand Disks have #% increased Area of Effect
e:3831171903|30	Scarred Faith
cdef:4147510958	Sealed Skills have # to maximum Seals
cde:3384867265	Sealed Skills have #% increased Seal gain frequency
e:631174205	Shade duration is infinite
e:4025171873	Shades cannot be damaged by enemies while you have no Equipped Helmet
def:3725547027	Shades have #% increased maximum Life
e:2535267021	Share Charges with Allies in your Presence
de:1689748350	Shield Skills fully Break Armour when they Heavy Stun targets
e:4256314560	Shocks you when you reach maximum Power Charges
ef:2951841104	Shrine Buffs you gain become Vampiric Shrine Buffs
e:4245256219	Skill Gems have no Attribute Requirements
e:467146530	Skills Cost Divinity instead of Mana or Life
e:4117005593	Skills Gain #% of Damage as Chaos Damage per 3 Life Cost
e:3605834869	Skills Gain #% of Mana Cost as Extra Life Cost
i:2728425538	Skills Gain #% of damage as Extra Lightning damage per 50 Runic Ward Cost
e:650991853	Skills can build and retain Combo regardless of Weapon Set
e:3947148752	Skills deal #% increased Damage per Connected Red Support Gem
e:7517087	Skills detonated by Detonators deal #% more Damage
e:2638381947	Skills from Corrupted Gems have #% increased Cost Efficiency during any Flask Effect
e:2035336006	Skills from Corrupted Gems have #% of Mana Costs Converted to Life Costs
efi:4264461288	Skills generate # Glory when you Warcry
e:396200591	Skills have # seconds to Cooldown
e:1571939898	Skills have #% chance to not expend their Cooldowns when used
defr:2942439603	Skills have #% chance to not remove Charges but still count as consuming them
e:3024873336	Skills have #% chance to not remove Elemental Infusions but still count as consuming them
de:2150661403	Skills have #% chance to not remove Elemental Infusions but still count as consuming them if you've lost an Archon Buff in the past 6 seconds
e:610095670	Skills have #% increased Critical Hit Chance per Connected Blue Support Gem
e:1943936136	Skills have #% increased Skill Speed per Connected Green Support Gem
e:3982604001	Skills have #% longer Perfect Timing window during effect
e:2942704390	Skills have +# to Limit
de:3200877707	Skills have a #% chance to not consume Glory
e:1373370443	Skills have a #% longer Perfect Timing window
e:2838161567	Skills reserve 50% less Spirit
dei:530097047	Skills used while Readied have #% increased Area of Effect
e:2538411280	Skills which Empower an Attack have #% chance to not count that Attack
dei:4001105802	Skills which Throw Traps have +# Cooldown use
ef:1094683419	Skills which can be boosted by Elemental Ground Surfaces can also be Boosted by Blood Ground
e:277471322	Skills which create Bells have # to Limit
defi:2544540062	Skills which create Fissures have a #% chance to create an additional Fissure
e:3799657280	Skills which leap into the air Trigger Thunderous Impact when you land
e:3559798747	Skills which leap into the air grant Agility when you land
e:2480962043	Skills which require Glory generate # Glory every 2 seconds
e:3220658658	Skills which require Glory generate # Glory every second if you have used a Life Flask Recently
e:2940260479	Slam Skills you use yourself cause an additional Aftershock
e:4236459278	Slam Skills you use yourself have #% increased Aftershock Area of Effect
e:2323782229	Slaying Rare Monsters in Area pauses the Delirium Mirror Timer for 1 second
e:2323782229	Slaying Rare Monsters in Map pauses the Delirium Mirror Timer for 1 second
e:1316656343	Small Passive Skills in Radius also grant # to maximum Life
e:1294464552	Small Passive Skills in Radius also grant # to maximum Mana
def:2610562860	Small Passive Skills in Radius also grant #% chance to Blind Enemies on Hit with Attacks
def:2840989393	Small Passive Skills in Radius also grant #% chance to Poison on Hit
def:944643028	Small Passive Skills in Radius also grant #% chance to inflict Bleeding
def:533892981	Small Passive Skills in Radius also grant #% increased Accuracy Rating
def:1285594161	Small Passive Skills in Radius also grant #% increased Accuracy Rating with Bows
cdef:3858398337	Small Passive Skills in Radius also grant #% increased Armour
cdef:1426522529	Small Passive Skills in Radius also grant #% increased Attack Damage
cdef:1309799717	Small Passive Skills in Radius also grant #% increased Chaos Damage
def:3088348485	Small Passive Skills in Radius also grant #% increased Charm Effect Duration
cdef:2442527254	Small Passive Skills in Radius also grant #% increased Cold Damage
def:1087108135	Small Passive Skills in Radius also grant #% increased Curse Duration
def:1834658952	Small Passive Skills in Radius also grant #% increased Damage against Enemies with Fully Broken Armour
def:1892122971	Small Passive Skills in Radius also grant #% increased Damage if you have Consumed a Corpse Recently
def:266564538	Small Passive Skills in Radius also grant #% increased Damage while Shapeshifted
def:3752589831	Small Passive Skills in Radius also grant #% increased Damage while you have an active Charm
def:1202697865	Small Passive Skills in Radius also grant #% increased Damage with Ambushing Skills
def:945774314	Small Passive Skills in Radius also grant #% increased Damage with Bows
def:517664839	Small Passive Skills in Radius also grant #% increased Damage with Crossbows
def:1441232665	Small Passive Skills in Radius also grant #% increased Damage with Daggers
def:147764878	Small Passive Skills in Radius also grant #% increased Damage with Hits against Rare and Unique Enemies
def:1852184471	Small Passive Skills in Radius also grant #% increased Damage with Maces
def:1590846356	Small Passive Skills in Radius also grant #% increased Damage with Plant Skills
def:821948283	Small Passive Skills in Radius also grant #% increased Damage with Quarterstaves
def:2809428780	Small Passive Skills in Radius also grant #% increased Damage with Spears
def:1417549986	Small Passive Skills in Radius also grant #% increased Damage with Swords
def:1160637284	Small Passive Skills in Radius also grant #% increased Damage with Warcries
def:3409275777	Small Passive Skills in Radius also grant #% increased Elemental Ailment Threshold
cdef:3222402650	Small Passive Skills in Radius also grant #% increased Elemental Damage
def:1552666713	Small Passive Skills in Radius also grant #% increased Energy Shield Recharge Rate
cdef:1994296038	Small Passive Skills in Radius also grant #% increased Evasion Rating
cdef:139889694	Small Passive Skills in Radius also grant #% increased Fire Damage
def:394473632	Small Passive Skills in Radius also grant #% increased Flammability Magnitude
def:1773308808	Small Passive Skills in Radius also grant #% increased Flask Effect Duration
def:830345042	Small Passive Skills in Radius also grant #% increased Freeze Threshold
cdef:1417267954	Small Passive Skills in Radius also grant #% increased Global Physical Damage
def:255840549	Small Passive Skills in Radius also grant #% increased Hazard Damage
def:4122481434	Small Passive Skills in Radius also grant #% increased Impale Magnitude
def:980177976	Small Passive Skills in Radius also grant #% increased Life Recovery from Flasks
cdef:2768899959	Small Passive Skills in Radius also grant #% increased Lightning Damage
def:3774951878	Small Passive Skills in Radius also grant #% increased Mana Recovery from Flasks
def:3256879910	Small Passive Skills in Radius also grant #% increased Mana Regeneration Rate
def:1337740333	Small Passive Skills in Radius also grant #% increased Melee Damage
def:2421151933	Small Passive Skills in Radius also grant #% increased Melee Damage if you've dealt a Projectile Attack Hit in the past eight seconds
ef:793875384	Small Passive Skills in Radius also grant #% increased Minion Accuracy Rating
def:1007380041	Small Passive Skills in Radius also grant #% increased Parry Damage
def:455816363	Small Passive Skills in Radius also grant #% increased Projectile Damage
def:288364275	Small Passive Skills in Radius also grant #% increased Projectile Damage if you've dealt a Melee Hit in the past eight seconds
def:4042144317	Small Passive Skills in Radius also grant #% increased Shade duration
def:3513818125	Small Passive Skills in Radius also grant #% increased Shock Duration
cdef:1137305356	Small Passive Skills in Radius also grant #% increased Spell Damage
def:484792219	Small Passive Skills in Radius also grant #% increased Stun Threshold
def:654207792	Small Passive Skills in Radius also grant #% increased Stun Threshold if you haven't been Stunned Recently
def:1320662475	Small Passive Skills in Radius also grant #% increased Thorns damage
def:2108821127	Small Passive Skills in Radius also grant #% increased Totem Damage
def:442393998	Small Passive Skills in Radius also grant #% increased Totem Life
def:1145481685	Small Passive Skills in Radius also grant #% increased Totem Placement speed
def:836472423	Small Passive Skills in Radius also grant #% increased Trap Damage
cdef:1602294220	Small Passive Skills in Radius also grant #% increased Warcry Speed
ef:1129429646	Small Passive Skills in Radius also grant #% increased Weapon Swap Speed
def:3666476747	Small Passive Skills in Radius also grant #% increased amount of Life Leeched
def:3700202631	Small Passive Skills in Radius also grant #% increased amount of Mana Leeched
def:1039268420	Small Passive Skills in Radius also grant #% increased chance to Shock
cdef:3665922113	Small Passive Skills in Radius also grant #% increased maximum Energy Shield
e:1809641701	Small Passive Skills in Radius also grant #% increased maximum Life
e:1247628870	Small Passive Skills in Radius also grant #% increased maximum Mana
e:860443350	Small Passive Skills in Radius also grant #% reduced Freeze Duration on you
e:3474941090	Small Passive Skills in Radius also grant #% reduced Ignite Duration on you
e:1627878766	Small Passive Skills in Radius also grant #% reduced Shock duration on you
e:2264240911	Small Passive Skills in Radius also grant #% to Chaos Resistance
e:2884937919	Small Passive Skills in Radius also grant #% to Cold Resistance
e:2948688907	Small Passive Skills in Radius also grant #% to Fire Resistance
e:3994876825	Small Passive Skills in Radius also grant #% to Lightning Resistance
def:316295639	Small Passive Skills in Radius also grant Add #% of maximum Energy Shield to your Ailment Threshold
def:3231324164	Small Passive Skills in Radius also grant Add #% of maximum Energy Shield to your Stun Threshold
def:318092306	Small Passive Skills in Radius also grant Attack Hits apply Incision
def:4142814612	Small Passive Skills in Radius also grant Banner Skills have #% increased Area of Effect
def:2690740379	Small Passive Skills in Radius also grant Banner Skills have #% increased Duration
def:4089835882	Small Passive Skills in Radius also grant Break #% increased Armour
def:1494950893	Small Passive Skills in Radius also grant Companions deal #% increased Damage
def:2638756573	Small Passive Skills in Radius also grant Companions have #% increased maximum Life
def:1896066427	Small Passive Skills in Radius also grant Damage Penetrates #% Cold Resistance
def:1432756708	Small Passive Skills in Radius also grant Damage Penetrates #% Fire Resistance
def:868556494	Small Passive Skills in Radius also grant Damage Penetrates #% Lightning Resistance
def:4258000627	Small Passive Skills in Radius also grant Dazes on Hit
def:3395186672	Small Passive Skills in Radius also grant Empowered Attacks deal #% increased Damage
def:787297801	Small Passive Skills in Radius also grant Fragment Skills deal #% increased Damage
def:3065378291	Small Passive Skills in Radius also grant Herald Skills deal #% increased Damage
def:4162678661	Small Passive Skills in Radius also grant Mark Skills have #% increased Skill Effect Duration
def:2202308025	Small Passive Skills in Radius also grant Mark Skills have #% increased Use Speed
def:2954360902	Small Passive Skills in Radius also grant Minions deal #% increased Damage
def:30438393	Small Passive Skills in Radius also grant Minions have #% additional Physical Damage Reduction
def:378796798	Small Passive Skills in Radius also grant Minions have #% increased maximum Life
def:1756380435	Small Passive Skills in Radius also grant Minions have #% to Chaos Resistance
def:3225608889	Small Passive Skills in Radius also grant Minions have #% to all Elemental Resistances
def:2107703111	Small Passive Skills in Radius also grant Offerings have #% increased Maximum Life
def:2952321065	Small Passive Skills in Radius also grant Shades have #% increased maximum Life
def:473917671	Small Passive Skills in Radius also grant Triggered Spells deal #% increased Spell Damage
i:3461972910	Snares targets Hit
e:1404607671	Soul Eater
e:4106787208	Spear Skills inflict a Bloodstone Lance on Hit, up to a maximum of 30 on each target
e:2653175601	Spell Hits Gain #% of Damage as Extra Chaos Damage per Curse on target
e:1548338404	Spell Hits Gain #% of Damage as Extra Physical Damage per Curse on target
cdef:1967040409	Spell Skills have #% increased Area of Effect
r:267552601	Spell damage Penetrates #% of enemy Elemental Resistances while on Low Runic Ward
cdef:555706343	Spells Gain #% of Damage as extra Chaos Damage
e:1013492127	Spells fire # additional Projectiles Spells fire Projectiles in a circle
e:2624631072	Spells have # second to Total Cast Time
ef:1493485657	Spells have #% increased Cooldown Recovery Rate
e:2348696937	Spells have a #% chance to inflict Withered for 4 seconds on Hit
e:1088082880	Spells which cost Life Gain #% of Damage as Extra Physical Damage
e:582172718	Spells which do not already consume Power Charges consume a Power Charge if able to deal #% more Damage
e:1350284505	Spells you cast remove #% of your maximum Life from a nearby Minion to deal #% more Damage
ef:608798325	Spend a Power Charge if able when you Hit an enemy to Trigger Moonbeams
ef:3114348029	Spend an Endurance Charge if able when you Slam to Trigger Crater
e:4290456298	Storm Skills have +# to Limit
e:2230687504	Strength can satisfy other Attribute Requirements of Melee Weapons and Melee Skills
e:1356652854	Strike skills which create Bells are Ancestrally Boosted
i:515817883	Strikes are Ancestrally Boosted, no more than once every # seconds
efir:3675300253	Strikes deal Splash Damage
e:2392272770	Strongboxes in Map summon Bloodbound Rare monsters
er:3686997387	Stun Threshold is Doubled while Blocking
e:2091914619	Surprise enemies in your Presence when you break Stealth
e:1161309333	Sword Skills Convert #% of Physical Damage to Chaos Damage
de:1669696904	Sword Skills used from Ready Stance have #% chance to be Echoed
e:2684397842	Take # Chaos Damage per second per Entropic Wasting while not on Low Life
e:3164544692	Take # Chaos damage per second per Endurance Charge
e:2518598473	Take # Fire Damage when you Ignite an Enemy
e:3181887481	Take #% of Mana Costs you pay for Skills as Physical Damage
e:2353271269	Take Physical Damage equal to #% of your maximum Life plus maximum Energy Shield when you Raise a Zombie
e:3895681968	Take Physical Damage equal to #% of your maximum Life when you use an Attack Physical damage taken this way causes Blood Loss
e:4294267596	Take no Extra Damage from Critical Hits
e:445314012	Targets Blinded by you cannot inflict Damaging Ailments
e:3679978192	Targets Cursed by you have #% increased Life Regeneration Rate
e:1153919467	Targets affected by Abyssal Wasting in your Presence have double Power
e:3963171183	Targets affected by Abyssal Wasting you inflict are Blinded
e:2668499289	Targets affected by Abyssal Wasting you inflict are Debilitated
e:4097102799	Targets affected by Abyssal Wasting you inflict are Hindered
eir:1755296234	Targets can be affected by # of your Poisons at the same time
r:2889034188	Targets that are Blinded, Maimed, and Bleeding cannot Evade your Hits
e:62819277	Targets you Fully Armour Break count as on Full Life
e:1929400924	Targets you have Extracted Impale from cannot ever recover life
ce:3984146263	Tempest Bells are destroyed after an additional # Hits
cdefi:1058934731	Temporary Minion Skills have # to Limit of Minions summoned
e:3783473032	The Bodach haunts your Presence
e:1010703902	The Effect of Blind on you is reversed
e:2955966707	The Effect of Chill on you is reversed
ef:3595175826	The final bolt of Crossbow Attacks inflicts Bleeding on Hit
e:3963944561	The first unearthed Runic Monster will be a Rare Monster in Map
e:2079437353	The next # Fire Spell you cast after gaining a Fire Infusion is Ancestrally Boosted
e:2980117882	This Flask cannot be Used but applies its Effect constantly
e:3384885789	This Weapon's Critical Hit Chance is #%
ei:2733960806	This item gains bonuses from Socketed Items as though it was Boots
ei:1856590738	This item gains bonuses from Socketed Items as though it was Gloves
e:1087787187	This item gains bonuses from Socketed Items as though it was a Body Armour
ei:1458343515	This item gains bonuses from Socketed Items as though it was a Helmet
e:2044810874	This item gains bonuses from Socketed Items as though it was a Shield
e:150590298	This item gains bonuses from Socketed Soul Cores as though it was also Boots
e:3915618954	This item gains bonuses from Socketed Soul Cores as though it was also Gloves
e:3773763721	This item gains bonuses from Socketed Soul Cores as though it was also a Helmet
e:231726304	This item gains bonuses from Socketed Soul Cores as though it was also a Shield
r:1871622140	Thorns Damage is Lucky against targets with Fully Broken Armour
e:3414243317	Thorns can Retaliate against all Hits
e:672677301	Totems gain Fire Thorns damage equal to #% of their maximum Life
r:602344904	Transforms all Cold and Lightning modifiers on the item into equivalent Fire modifiers
r:1433896639	Transforms all Fire and Cold modifiers on the item into equivalent Lightning modifiers
r:1624833382	Transforms all Fire, Cold and Lightning modifiers on the item into equivalent Chaos modifiers
i:3394747091	Trap Rearm time is # second
deir:138409382	Traps have #% Surpassing Chance to Rearm
e:3831171903|37	Trarthan Rebellion Technique
er:2244366478	Treat Cold Damage as though it was Physical for determining Impale Magnitude
ef:101185621	Trigger Accelerated Growth when you Drench an enemy
e:3986672321	Trigger Anchor Drop Skill when you Heavy Stun Rare and Unique Enemies
e:3867813601	Trigger Blood Moon Crystals on Hitting a Bleeding and Frozen target
ef:1374233449	Trigger Blood Nova when you use a Life Flask
ef:4084872391	Trigger Blood Pool when your Sand Disks expire
e:2337511657	Trigger Curtain Call when your Marks Activate
e:3371943724	Trigger Decompose every 1.2 metres travelled
ef:2083919829	Trigger Elemental Discharge when you Consume Ignite
e:826162720	Trigger Ember Fusillade Skill on casting a Spell
ef:4097332380	Trigger Engulf In Darkness on Hit with Chaos Skills
e:2127869466	Trigger Eternal Screams when you Pin a target
ef:1549421412	Trigger Flesh Chunks on kill
e:3031500682	Trigger Geyser Skill when you use a Flask
ef:4172329735	Trigger Ice Fragments when you Hit a Frozen enemy
ef:3566888924	Trigger Impaling Blade when you Heavy Stun an enemy
e:704919631	Trigger Lightning Bolt Skill on Critical Hit
e:1066797965	Trigger Raise Husk if a Minion is killed this way
ef:4101210464	Trigger Skittering Stone on Slam
e:811217923	Trigger Spark Skill on killing a Shocked Enemy
e:3504276588	Trigger Suspend in Time on casting a Spell
ef:784771706	Trigger Toxic Pustule when you Poison an enemy
def:3067892458	Triggered Spells deal #% increased Spell Damage
e:4007938693	Triggers Level # Manifest Dancing Dervishes on Rampage
e:3831171903|25	Trusted Kinship
e:3509044263	Unaffected by Bleeding
i:1137147997	Unblockable
e:1687516250	Undead Minions cannot be killed
e:3563595647	Undead Minions deal #% more damage per 5% of maximum Life they have missing
e:1176947534	Undead Minions have #% reduced Reservation
en:3371085671	Unique Monsters have # additional Rare Modifier
e:2433436306	Unstable Breaches in Map have #% increased chance to contain Vruun, Marshal of Xesht
e:3762913035	Unstable Breaches in Map spawn an additional Rare Monster when Stabilised
e:4104094246	Unstable Breaches in Map take an additional second to collapse after timer is filled
er:1683578560 e:3831171903|3	Unwavering Stance
cdef:3891355829|2	Upgrades Radius to Large
def:3891355829|1	Upgrades Radius to Medium
cef:3891355829|3	Upgrades Radius to Very Large
er:1207517985	Use a Random Charm when you Deflect a Hit
i:2778646494	Used when you are affected by a Slow
i:1691862754	Used when you become Frozen
i:585126960	Used when you become Ignited
i:1412682799	Used when you become Poisoned
i:3699444296	Used when you become Shocked
i:1810482573	Used when you become Stunned
i:4010341289	Used when you kill a Rare or Unique enemy
e:3832076641	Used when you release a skill with Perfect Timing
i:3676540188	Used when you start Bleeding
i:3310778564	Used when you take Chaos damage from a Hit
i:2994271459	Used when you take Cold damage from a Hit
i:3854901951	Used when you take Fire damage from a Hit
i:2016937536	Used when you take Lightning damage from a Hit
e:2777675751	Using a Mana Flask grants Guard equal to #% of Flask's recovery amount for 4 seconds
e:2257118425 e:3831171903|20	Vaal Pact
e:3871299443	Verisium Remnants have +#% chance to add an additional Runic Modifier in Map
e:1132041585	Virtuous
ef:1516616862	Walking Calamity remains active in Werewolf and Wyvern Forms
defi:1434716233	Warcries Empower an additional Attack
er:11014011	Warcries Explode Corpses dealing #% of their Life as Physical Damage
i:1531223780	Warcries grant # Rage per 5 Power of Enemies in range
ef:1926991362	Warcries inflict Blind
def:2567751411	Warcry Skills have #% increased Area of Effect
e:2796170852	Wayfarer
e:623135279	When Corrupted Blood reaches half your maximum Life, remove it to gain Petrified Blood
e:603021645	When a Party Member in your Presence Casts a Spell, you Sacrifice #% of Mana and they Leech that Mana
r:2390027291	When socketed, transforms all Fire and Lightning modifiers to equivalent Cold modifiers
n:4029996157	When stealing #, instead become possessed by a random Azmerian Spirit for 20 seconds
n:3139889462	When stealing #, instead gain a random Abyss Modifier for 20 seconds
n:1030618737	When stealing #, instead gain a random Rare Monster Modifier for 20 seconds
n:507999380	When stealing #, instead gain a random Runic Modifier for 20 seconds
n:1263439668	When stealing #, instead gain a random Shrine buff for 20 seconds
e:447757144	When you Consume a Charge Trigger Chaotic Surge to gain # Chaos Surge
e:331648983	When you Reload, triggers Gemini Surge to alternately gain # Cold Surge or # Fire Surge
e:619764700	When you cast a Spell, set a Mana Flask with greater than 50% of maximum Charges remaining to 50% That Spell deals #% more Chaos Damage over Time per Flask Charge removed this way
r:3353733343	When you generate a Frenzy Charge, Allies in your Presence generate that Charge instead
r:1323701627	When you generate a Power Charge, Allies in your Presence generate that Charge instead
r:3257561708	When you generate an Endurance Charge, Allies in your Presence generate that Charge instead
e:2913235441	When you kill a Rare monster, you gain its Modifiers for 60 seconds
r:293832783	When you stop Sprinting, gain Guard equal to #% of maximum Life per second spent Sprinting, up to a maximum of 20%, for 4 seconds
e:3831171903|11 e:3849554033	Whispers of Doom
e:3831171903|32	Wildsurge Incantation
e:2626360934	Wind Skills which can be boosted by Elemental Ground Surfaces count as being boosted by Chilled Ground
e:1555892157	Wind Skills which can be boosted by Elemental Ground Surfaces have #% chance to count as being boosted by Ignited Ground
e:279110104	Withered does not expire on Enemies Ignited by you
e:3194290915	Withered you inflict also increases Fire Hit Damage Taken
e:1354656031	Withered you inflict has infinite Duration
e:3831171903|17	Withering Disintegration
e:2889272422	Wombgifts have #% chance to drop one Level higher in Map
r:1937310173	You Recoup #% of Damage taken by your Offerings as Life
e:3429986699	You and Allies in your Presence have #% increased Accuracy Rating
e:3408222535	You and Allies in your Presence have #% increased Attack Speed
e:281990982	You and Allies in your Presence have #% increased Cast Speed
e:36954843	You and Allies in your Presence have #% increased Cooldown Recovery Rate
e:1404134612	You and Allies in your Presence have #% to Chaos Resistance
e:3774577097	You are Blind
e:2366265328	You are Blood-Soaked
e:2177148618	You are Cursed with Despair
i:1133045724	You are Immune to Bleeding
e:2635869389	You are Unaffected by Ignite
e:1953432004	You are Unaffected by Poison
e:356835700	You are considered on Low Life while at #% of maximum Life or below instead
e:664024640	You can Socket an additional copy of each Lineage Support Gem, in different Skills
def:3379340589	You can apply # Maximum Impales on targets
ei:30642521	You can apply # additional Curses
e:603573028	You can have any number of Companions of different types
e:1888024332	You can have two Companions of different types
e:853326030	You can only Socket # Ruby Jewel in this item
e:3598729471	You can only Socket Emerald Jewels in this item
e:4031148736	You can only Socket Ruby Jewels in this item
e:21302430	You can only Socket Sapphire Jewels in this item
e:3635316831	You can wield Two-Handed Axes, Maces and Swords in one hand
e:1536107934	You cannot Sprint
e:2306924373	You cannot be Chilled for # second after being Chilled
e:2996245527	You cannot be Chilled or Frozen
e:3612464552	You cannot be Frozen for # second after being Frozen
n:721014846	You cannot be Hindered
e:947072590	You cannot be Ignited for # second after being Ignited
e:215346464	You cannot be Shocked for # second after being Shocked
e:993866933	You cannot increase the Rarity of Items found
e:423304126	You count as on Full Mana while at #% of maximum Mana or above
e:1948890843	You count as on Low Life
e:2808883319	You count as on Low Life if you reached Low Life in the past # second
e:3154256486	You count as on Low Life while at #% of maximum Mana or below
e:1143240184	You count as on Low Mana while at #% of maximum Life or below
e:1195849808	You gain Onslaught for # seconds on Kill
e:1736538865	You have Consecrated Ground around you while stationary
e:3708215182	You have Divine Strikes while your Armour is Fully Broken
e:2166516938	You have Executioner
de:3007552094	You have Unholy Might
e:2592455368	You have a Smoke Cloud around you while stationary
e:3070990531	You have no Accuracy Penalty at Distance
er:4058681894	You have no Critical Damage Bonus
e:1776968075	You have no Elemental Resistances
e:854225133	You have no Life Regeneration
e:821104260	You have no Lightning Resistance
e:3148264775	You have no Spirit
e:2350411833	You lose #% of maximum Energy Shield per second
er:2905515354	You take #% of damage from Blocked Hits
de:3694078435	You take #% of damage from Blocked Hits while Blocking
e:2022332470	You take Fire Damage instead of Physical Damage from Bleeding
e:817816863	Your Armour cannot be Broken
e:2516303866	Your Critical Damage Bonus is 250%
e:4159551976	Your Critical Hit Chance cannot be Rerolled
r:1919509054	Your Energy Shield Recharge starts when your Minions are Revived by the timer
de:886088880	Your Heavy Stun buildup empties #% faster
e:2890792988	Your Hits can Penetrate Elemental Resistances down to a minimum of -50%
e:2397460217	Your Life Flask also applies to your Minions
e:798767971	Your Maximum Resistances are #%
e:2689440364	Your Minions Gain Unholy Might for # second when they Revive
cdef:1265767008	Your Minions are Gigantic if they have Revived Recently
ef:2092597503	Your Sand Disks are Vampiric
i:3324146951	Your Sand Disks deal #% more Damage against Frozen enemies
e:1956823238	Your Skills treat Electrocuted targets as though also Frozen Can Consume Electrocution from targets as though it was Freeze
i:2415342869	Your Strikes are Holyflame Boosted once every # seconds
i:3950762415	Your Strikes are Vampirically Boosted once every # seconds
e:2957328852	Your Strikes are Vampirically Boosted once every 6 seconds
e:4014597130	Your Totems Ignite Enemies within a radius of 2 metres as though dealing Base Fire Damage equal to #% of their maximum Life
e:3091132047	Your base Energy Shield Recharge Delay is # second
e:3322550838	Your current Energy Shield is added to your Armour for determining your Physical Damage Reduction from Armour
e:758226825	Your maximum Energy Shield is equal to #% of your Strength
er:50721145	Your speed is unaffected by Slows
er:3128773415	Your speed is unaffected by Slows while Sprinting
e:1315418254 e:3831171903|33	Zealot's Oath
"""
