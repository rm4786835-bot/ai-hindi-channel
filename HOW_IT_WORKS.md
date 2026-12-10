# Three YouTube channels — daily automation (all free)

| Channel | id prefix | day 01 = | json "channel" | brand (watermark) | Long publish | Short publish |
|---|---|---|---|---|---|---|
| Tech + AI (rm4786835) | dayNN | 2026-10-25 | tech | AI Hindi | 18:00 IST | 19:00 IST |
| English (mouryarahul37, "the end of life") | engNN | 2026-10-26 | english | Roz Ki English | 08:00 IST | 13:00 IST |
| Money + Mind (rm0199482) | moneyNN | 2026-10-26 | money | Paisa Psychology | 20:00 IST | 21:00 IST |
| Action stories (new 4th channel) | actNN (NN = 01, 02, … per episode) | first episode once YT_TOKEN_ACTION exists | action | Action Kahani | 21:30 IST (Mon/Wed/Fri) | 22:30 IST |

Plans: plan.json (tech, long only on days that have "long"), plan_english.json (long + short every day), plan_money.json (long + short every day).

Flow per id: write scripts/<id>.txt (long), scripts/<id>_short.txt, scripts/<id>.json → push → GitHub Actions "Build videos" renders (free edge-tts voices),
creates release <id>, uploads to YouTube with the official API (upload_youtube.py), and marks the release with uploaded.txt.
If a channel's secret is missing the upload retries on the next run. Times in json: publish_long / publish_short (ISO with +05:30);
if the time is in the future the video is uploaded private and YouTube makes it public at that time.

Script format: "# Section" lines; every sentence = one caption screen; numbers as words; no emoji in .txt.
English channel: a line starting with "EN:" is spoken by the Indian-English voice and shown in yellow; explain in Hindi, model sentences in EN lines.
json keys: day, channel, brand, publish_long, publish_short, title, short_title, thumb [big, sub], description (with "Chapters:\n{chapters}" if long), short_description, tags.
NO emoji in "thumb" text: the thumbnail font cannot draw them (they show as empty boxes). Footage "@" lines: put the two most
concrete nouns first (e.g. "cinema seats theater", not "old cinema hall interior") — the search falls back to the first two words.
To re-render a video that was built but never uploaded (e.g. after fixing its script), add json "rebuild": "<new word>";
the next build deletes that never-uploaded release and renders it again once.

## QUALITY MODE (from 10 Dec 2026) — overrides "Growth mode" and "High-volume Shorts" below
Why: after about 45 days the volume approach failed. Tech channel (UCHPMy7nkBRjsxoboR8I2L9Q): 154 videos, 1,252 views, 2 subscribers;
Shorts held viewers about 16 seconds and only about 22% of Shorts views were "engaged"; all long videos together got 83 views.
Paisa Psychology (@rahulmourya-n8d): about 250 videos, about 1,100 views, 5 subscribers. The money channel also hit YouTube's daily
upload limit. YouTube does not monetize "inauthentic content" (July 2026 clarification): generic/repetitive or templated videos,
emotionally manipulative or distressing videos, and AI personas talking about sensitive topics such as finance or health — and the
YPP review judges the whole channel. So: fewer videos, each one specific, useful and different.

Per channel per day: 1 long video + 2 regular Shorts (9 uploads a day in total, was about 22).
NO talking faces (9 Dec 2026): Rahul rejected the 3D cartoon mascot and realistic AI faces — no more scripts/mascot files.
Every video uses real HD stock footage only.
- Money long = a REAL STORY every day (successNN, 20:00; success38 stays at 14:00). See "Real stories" below.
  PLUS a fictional family-drama story film on Mon/Wed/Fri only (moneyNN.txt, 14:00; Rahul asked to keep fiction too, 9 Dec 2026),
  same rules as "Big emotional story films" with QUALITY MODE limits: every premise new, no distress bait, "यह कहानी काल्पनिक है".
  Fiction themes to rotate (Rahul, 9 Dec 2026): प्रेम कहानी (clean love story), नौकरी की कहानी (job/workplace), अच्छा आदमी बनाम
  बुरा आदमी (two people's choices and their results), दोस्ती और धोखा (friend's betrayal; a fictional nameless desh-virodhi gang at most
  once a month — never a real group, religion, community or region; no attack or violence detail; justice wins), plus family dramas.
  On Tue/Thu/Sat/Sun moneyNN holds only the 2 Shorts.
- Tech long every day, SEARCH-FIRST: one concrete problem or how-to that Indians actually search for (e.g. phone storage full,
  UPI payment failed but money deducted, WhatsApp account hacked, phone heating, battery drain, Aadhaar/PAN link status, spam calls).
  Check the phrase with web search first and use only current, verified steps. Title starts with the searched phrase
  (e.g. "Phone Storage Full? 7 तरीके…"), not with an invented family-drama story; at most a 2–3 sentence example inside the video.
  First two description lines answer the question; tags = the exact search phrases.
- Every video must add something specific: exact menu paths, real numbers checked the same day, a real recent case with its source.
  No filler, no generic motivation.
- Money Shorts: both are REAL too — one teaser of today's real story, one turning-point moment of a different real person
  (or a true "क्या आप जानते हैं?" fact). No distress bait: no titles promising tears, no deaths or suffering used for shock.

- Weekly review (Sundays): read learnings.md, pull the tech channel's analytics with the free monthly vidIQ credits
  (never buy credits), write what worked / what to stop into learnings.md, and follow learnings.md every day.

## Real stories (Paisa Psychology long video, every day from 10 Dec 2026)
Rahul wants long videos of many different REAL stories — the kinds of true stories that books get written about.
Rotate: business "रंक से राजा" builders (about half the week, Indian first — see BUSINESS FIRST below), survival against odds,
real rescues and incidents (e.g. tunnel/cave/flood rescues), bravery (soldiers, police, firefighters, ordinary citizens),
sports comebacks, scientists and inventors, social change-makers and unsung heroes, true stories from Indian history.
Rahul also asked (9 Dec 2026, 22:14) for these kinds — tell them as TRUE stories too, mixed into the rotation:
- सच्ची प्रेम कहानियाँ of public figures (e.g. P. K. Mahanandia cycling from India to Sweden for his wife), clean and respectful.
- नौकरी / career struggle: real people who fought for a job or rose from a small job (exam toppers from poor homes, a peon or
  clerk who became an officer, people who lost a job and rebuilt) — only public, well-reported people.
- अच्छा आदमी बनाम बुरा आदमी: an honest officer, whistle-blower or hero set against a famous fraud or scam — only cases closed in
  court, facts only, no living private person named.
- दोस्ती और धोखा / देश के लिए: real betrayal-and-loyalty stories and bravery against terror (decorated soldiers, police, spies whose
  stories are officially public). No attack details or violence detail; never blame a religion, community or region; at most
  once a month (YouTube limits ads on terrorism topics).
14–18 minutes: 2100–2600 spoken words (COUNT), but only as long as the verified material allows — never pad.
BOOKS: never retell, summarize chapter by chapter, or copy text from any book — the book's words and structure belong to its author.
Take the FACTS from 2–3 reliable sources (Britannica, official sites, government records, major newspapers, published interviews)
and tell the story in our own words and our own order. A well-known book may be named once as a recommendation
("इनकी ज़िंदगी पर किताब भी लिखी गई है: <title>, <author>"), without describing its contents.
Not allowed: true crime with violence detail, private living people who are not public figures, ongoing court cases, politics.
Footage is generic real stock — never claim it shows the real person or place; no photos of the real person.
Same ids, file format and success_done.txt as "Real-life success stories" below; json "voice": "hi-IN-MadhurNeural",
"max_seconds": 3000, publish_long 20:00. Description: hook, sources, "दृश्य प्रतीकात्मक stock footage हैं", chapters, comment prompt.

## Real footage (free, Pixabay or Pexels)
If the PIXABAY_API_KEY (preferred) or PEXELS_API_KEY secret exists, every video uses real HD stock footage instead of the plain background, plus soft generated music.
In scripts put a line `@ english search words` before sentences to choose the footage (e.g. `@ indian student studying laptop`,
`@ office team meeting`, `@ rupee notes counting`). Use concrete, visual English words (2–5 words), change it every 1–3 sentences
so scenes follow the narration. Optional json keys: "stock_default" (fallback search), "thumb_query" (photo behind the thumbnail text).

## Story films (Money channel) — now Mon/Wed/Fri only at 14:00 (see QUALITY MODE)
Every day the money long video is a "कहानी फिल्म": a 12–16 minute original fictional Indian story (about 2000–2600 spoken words)
that teaches that day's plan_money.json topic through the characters' lives. json gets "voice": "hi-IN-MadhurNeural" (male storyteller)
and "story": true; the Short is a teaser of the story's most gripping moment. Footage lines follow each scene's mood and setting
(village, rain, hospital, office, family dinner). Description says "यह कहानी काल्पनिक है" and lists the money lesson.

## Action story films (4th channel, Mon/Wed/Fri)
Original survival / battle-royale-style action thrillers (island, 100 strangers, only one survives; betrayal, alliances, twist after twist).
15–20 minutes (2500–3200 words), male storyteller voice hi-IN-MadhurNeural, json "channel": "action", "brand": "Action Kahani", "voice", "story": true.
NEVER use the names, logos, maps, weapons names, characters or footage of BGMI/PUBG/Free Fire or any real game, film or brand — fully original
world and characters. No gore or glorified real-world violence; keep it cinematic and suitable for a general audience (no graphic injury detail).
Footage "@" lines: forest night, soldiers silhouette, helicopter, explosion distant, rain storm, abandoned building, running feet, sunrise.
Description: "यह कहानी काल्पनिक है". Episodes may continue a story arc ("भाग 1, भाग 2") to bring viewers back.

## Growth mode: 3 Shorts per id (replaced by QUALITY MODE above; file mechanics still apply)
Besides <id>_short.txt you can add <id>_short2.txt and <id>_short3.txt. Their titles/descriptions/publish times go in json
"extra_shorts": [{"title": ..., "description": ..., "publish": ISO}, {...}] (index 0 → _short2, 1 → _short3). Shorts are rendered at +12% speed.
Viral Short rules: 25–40 seconds (60–90 words), the first sentence is the hook and must create curiosity or emotion within 2 seconds,
one idea only, no intro/greeting, end with a line that loops back to the start or a cliffhanger ("भाग 2 में…").

## Big emotional story films — Mon/Wed/Fri only at 14:00 (Paisa Psychology is phone-verified; long videos allowed)
Since 2 Nov 2026 the money channel's long video is a BIG emotional family story: 20–25 minutes (about 3000–3700 spoken words),
json "max_seconds": 3000 so the length cap does not shorten it. Money lesson stays light, only in a short closing section.

## English channel = daily-life conversation stories (from 3 Nov 2026)
Two English voices: lines starting "EN:" = female character (en-IN-NeerjaNeural, yellow caption), "EN2:" = male character
(en-IN-PrakashNeural, light-blue caption). Hindi narrator (default voice) sets scenes and explains. Each long video is a story told
through a real everyday English conversation (chai stall, office, doctor, shop, phone call, interview, train, family dinner, friends),
then the key phrases and grammar are explained in Hindi, then a speaking drill. Character names stay the same across episodes
(Priya = EN, Rahul = EN2) so viewers follow them like a series.

## Real-life success stories (money channel, daily at 14:00 IST, id successNN)
12–13 minute documentary-style biographies of real people who built something big through struggle (founders, sportspeople,
scientists, social entrepreneurs; Indian and global). About 1700–1900 spoken words, MadhurNeural voice, max_seconds 3000.
BUSINESS FIRST (Rahul, 9 Dec 2026): he wants business "रंक से राजा" stories like Dhirubhai Ambani (petrol pump / Aden clerk) and
Ratan Tata, not action films. So pick business builders — founders and self-made businesspeople who rose from small jobs or small
towns (Indian first, global sometimes) — and use sportspeople/scientists only rarely. Example: success38 = Chandubhai Virani (Balaji Wafers).
Action story films stay OFF (Rahul dropped them).
STRICT ACCURACY: research with web search first and only state facts found in reliable sources (Britannica, official sites, major
newspapers); mark anecdotes with "कहा जाता है / बताया जाता है"; never invent quotes, numbers or dialogue; mention criticism or
controversies briefly and fairly. Footage is generic stock — never claim it shows the real person. Description cites the sources
and says scenes are stock footage. Structure: hook, childhood, early struggle, turning point, the big risk, setbacks, rise,
criticism (if any), legacy, 5 lessons, comment prompt asking whose story is next. Never repeat a person; keep a list in success_done.txt.

## Measured pace (3 Nov 2026)
Real rendered lengths: day10 = about 1550 spoken words → about 13 min; eng09 = about 1700 words (78 EN/EN2 lines, slower English voices) → about 16 min
(then sped up to the 14:45 cap); money09 = about 3300 words → about 26 min. So aim lower than the word ranges in the daily prompt:
tech long ≤ about 1400 words, English conversation episode ≤ about 1250 words (count EN lines too), money story about 3200 words.
en-IN-PrakashNeural (EN2) returns "No audio" from edge-tts; make_video.py now falls back to hi-IN-MadhurNeural for EN2 lines.

## High-volume Shorts (from 5 Nov 2026) — REPLACED by QUALITY MODE above (counts no longer apply)
Shorts per day: money 8 (<id>_short.txt … <id>_short8.txt), english 5, tech 5. extra_shorts in json lists Shorts 2..N in order.
Proven viral Shorts formats to rotate: complete 30-second emotional mini-stories with a twist (money); "क्या आप जानते हैं?" money/life facts;
"इसे English में कैसे बोलेंगे?", "Spot the mistake", "1 word 3 meanings" (english); phone/AI tricks to try now, scam alerts (tech).
15–35 seconds, first 2 seconds = strongest line + strongest visual, end loops back or twists. Never duplicate an earlier Short.


## Realistic AI scenes (built 10 Dec 2026; waiting for Rahul's free Cloudflare keys)
Rahul (10 Dec): stock footage does not match the narration and does not look real. Fix: json "visuals": "real" makes the long
video from photorealistic AI film stills, one picture per "@" line, with slow zoom/pan and cross-fades (make_video.py --real,
anim2d.py REAL_STYLE). Pictures come from Cloudflare Workers AI FLUX-1-schnell: free 10,000 neurons a day, about 170 pictures,
enough for one long video a day. It needs repo secrets CF_ACCOUNT_ID and CF_API_TOKEN (Rahul adds them once). The free
Pollinations service now answers 402 after one picture from GitHub runners, so it cannot carry a video.
- Without the keys the build falls back to stock footage automatically (warning in the log), so "visuals": "real" is safe.
- In "real" videos write every "@" line as a full English scene description (who, where, era, action, light), e.g.
  "@ a smiling young Indian man in a simple white shirt serving tea at a small 1970s cinema canteen counter". Never name or
  copy a real person's face: describe an anonymous person. Add json "characters" (fixed look of the main person) for consistency.
- The upload marks these videos as "altered or synthetic content"; the description must say "दृश्य AI से बनाए गए हैं (नाट्य
  रूपांतरण), असली तस्वीरें नहीं".
- Which channels use it: a file visuals_real.txt lists them (one per line: money / tech / english). If it lists a channel, its
  long videos get "visuals": "real". Claude creates this file once Rahul has added the keys and liked the sample.
- Test: push a change to .github/real-test.txt → workflow "Realistic AI scenes test" → release "fonttest" gets real_sample.mp4.
