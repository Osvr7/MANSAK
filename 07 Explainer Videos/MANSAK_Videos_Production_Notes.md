# MANSAK Explainer Videos — Production Notes

Both videos are fully rendered (1920×1080, 30 fps, H.264 MP4, AAC audio) with Arabic voice-over, burnt-in Arabic subtitles and a separate .srt file.

**Accuracy notes.** All scenario visuals and comparison bars come from an illustrative simulation and are labelled “محاكاة افتراضية توضيحية / Simulated what-if” — they are not measured results. The only real-world figure shown is the 1,707,301 pilgrims of Hajj 1447H (GASTAT). The “Knowledge Graph” is MANSAK’s world model (pilgrims, groups, camps, routes, gates, schedules, capacities, buses, environment) shown as typed entities and relations; the “AI Planning Orchestrator” is MANSAK’s planning and analysis agent. MANSAK is presented as decision support only.

## Video 1 — Overview (1:06.6)

### 0:00.0–0:17.8 · التحدي · The challenge

**Visuals:** Aerial 3D view of the virtual Mina valley at night: tent field, three walkways to the Jamarat facility, buses on the Arafat corridor, thousands of glowing agents. Overlays appear in turn: capacity gauges on the routes, overlapping-schedule clocks, then a red pulse at a gate (one disruption).

**Narration:**

- `0:02.0` في أيامٍ معدودة،
- `0:03.8` يتحرك أكثر من مليون وسبعمئة ألف حاج بين المشاعر المقدسة.
- `0:10.3` طرقٌ محدودة السعة،
- `0:12.2` ومواعيد متداخلة،
- `0:14.0` وطارئٌ واحد قد يغيّر كل شيء.

### 0:17.8–0:27.3 · تقديم منسك · Introducing MANSAK

**Visuals:** The operational plan table (groups, departure times, routes, gates) dissolves row by row into data streams that build a wireframe digital twin of the valley with a scan line; title "منسك — توأم رقمي معرفي".

**Narration:**

- `0:17.8` منسك: توأمٌ رقمي معرفي،
- `0:20.4` يحوّل خطة الحج إلى بيئة افتراضية حية،
- `0:24.4` تُختبر قبل الموسم.

### 0:27.3–0:47.8 · كيف يعمل · How it works

**Visuals:** Close-up of three different cognitive agents (tired elderly pilgrim who decides to rest, a pilgrim losing hydration who heads to water, a group moving together) with live state cards; the Knowledge Graph rises with typed nodes and labelled relations; then the triad Agents → Knowledge Graph → AI Planning Orchestrator with flowing data.

**Narration:**

- `0:27.3` كل حاج فيها وكيلٌ ذكي: يتعب،
- `0:30.6` ويعطش، ويتذكر، ويقرر بنفسه.
- `0:34.1` وتربطه شبكة معرفية بمجموعته،
- `0:37.7` ومخيمه، وطريقه، وموعده.
- `0:41.1` ومنسّق التخطيط يراقب ذلك كله،
- `0:44.2` ليكشف المشكلة قبل أن تقع.
- `0:47.8` يختبر خطةً بديلة على الحجاج أنفسهم،

### 0:47.8–0:58.6 · الأثر · Impact

**Visuals:** Jamarat approach: overlapping time windows build queues and red density heat; a bottleneck alert names its cause; split screen original vs improved plan on the same pilgrims; comparison bars. Badge: simulated, illustrative.

**Narration:**

- `0:51.6` ويقارن النتائج،
- `0:53.3` ليصل صاحب القرار إلى خطة أكثر أمانًا.
- `0:58.6` منسك… نُحاكي اليوم،

### 0:58.6–1:06.6 · الختام · Closing

**Visuals:** MANSAK emblem and wordmark, tagline in Arabic and English, team credit.

**Narration:**

- `1:00.5` من أجل حجٍّ أكثر أمانًا غدًا.

## Video 2 — Technical explainer (3:31.5)

### 0:00.0–0:35.6 · فهم المشكلة · The problem

**Visuals:** Aerial of the virtual valley; counter to 1,707,301 pilgrims (GASTAT, Hajj 1447H); plan elements appear (scheduling, bus fleets, field teams with police/marshal/ambulance icons); a small delay propagates as a red cascade along routes to the Jamarat.

**Narration:**

- `0:02.2` في حج عام ١٤٤٧،
- `0:04.5` أدى أكثر من مليون وسبعمئة ألف حاج مناسكهم،
- `0:11.0` في أماكن محددة وأوقات محددة.
- `0:15.7` وتنظّم حركتهم خطةٌ تشغيلية:
- `0:19.1` جداول تفويج، وأساطيل حافلات،
- `0:22.6` وفرق ميدانية.
- `0:24.5` لكنها تُختبر غالبًا يوم التنفيذ نفسه،
- `0:28.4` وقد يتحول تأخيرٌ صغير في موقع
- `0:31.4` واحد إلى ازدحامٍ في مواقع أخرى.

### 0:35.6–0:55.0 · التوأم الرقمي · The digital twin

**Visuals:** Plan table streams into a wireframe twin; component list builds in order: map, capacities, ritual timetable (8–13 Dhul-Hijjah strip), pilgrim agents, buses, field teams.

**Narration:**

- `0:35.6` منسك توأمٌ رقمي معرفي،
- `0:38.0` يختبر فيه المخططون الخطة ويحسّنونها قبل الموسم.
- `0:43.5` تُبنى البيئة من الخريطة وسعات المواقع وجدول المناسك،
- `0:48.9` ثم يُضاف إليها الحجاج والحافلات والفرق الميدانية.

### 0:55.0–1:38.3 · الوكلاء المعرفيون · Cognitive agents

**Visuals:** A dot becomes an agent with four layers (profile, physical state, memory, group); the five-step cycle (observe → danger score → decide → act → remember) with a 0–100 danger gauge and named reasons; three agents reacting differently to the same heat; equations panel (density, hydration, fatigue, travel time) beside the LLM choosing only among feasible actions with a reason, and the rule fallback.

**Narration:**

- `0:55.0` لا يمثّل منسك الحاج بنقطة،
- `0:57.8` بل بوكيلٍ معرفي له ملفٌ شخصي،
- `1:00.8` وحالة جسدية، وذاكرة، ومجموعة.
- `1:04.2` في كل خطوة، يرصد ما حوله،
- `1:07.1` ويحسب درجة الخطر وأسبابها،
- `1:10.0` ثم يقرر، ويتحرك،
- `1:11.9` ويتذكر لماذا اختار.
- `1:14.4` الحاج المتعب يبطئ أو يستريح،
- `1:17.5` والمجموعة تحافظ على تماسكها،
- `1:20.6` والحرارة تستنزف الماء من الأجساد بصمت.
- `1:25.1` الكثافة والحرارة والتعب تُحسب بمعادلات،
- `1:29.1` والذكاء الاصطناعي يختار من الأفعال الممكنة فقط،
- `1:34.0` وإن تعذّر، تتولى القواعد القرار.

### 1:38.3–2:05.6 · الشبكة المعرفية · Knowledge Graph

**Visuals:** 3D rotating knowledge graph of 12 entity types with a legend; relations light up in sync with narration (pilgrim–group, group–camp/schedule, location–route–gate–capacity, bus–route, environment–locations) with labelled edges and travelling data pulses; then the triad: graph gives context, agents simulate behaviour, orchestrator evaluates the plan.

**Narration:**

- `1:38.3` وفي قلب منسك شبكةٌ معرفية تربط عناصر الحج ببعضها:
- `1:44.3` الحاج بمجموعته،
- `1:46.0` والمجموعة بمخيمها وموعد تفويجها،
- `1:49.7` والموقع بطرقه وبواباته وسعتها،
- `1:53.2` والحافلة بمسارها، والطقس بكل ذلك.
- `1:57.3` الشبكة تمنح السياق،
- `1:59.3` والوكلاء يحاكون السلوك،
- `2:01.7` ومنسّق التخطيط يقيّم الخطة.
- `2:05.6` يراقب المنسّق كل تشغيل:

### 2:05.6–2:23.6 · منسق التخطيط · AI Planning Orchestrator

**Visuals:** Orchestrator core monitors density vs capacity per gate, bus queues and risk alerts with reasons; six-part evidence report; improvement loop (test → analyse → improve → re-test) on the same pilgrims with a risk curve that flattens.

**Narration:**

- `2:08.2` الكثافة مقابل السعة،
- `2:10.3` وطوابير الحافلات،
- `2:12.2` وتنبيهات الخطر وأسبابها.
- `2:15.2` ثم يكتب تقريرًا مدعومًا بالأدلة،
- `2:18.4` ويُعاد الاختبار حتى تتوقف الخطة عن التحسن.

### 2:23.6–2:28.1 · السيناريوهات · Scenarios

**Visuals:** Title card for three simulated what-if scenarios.

**Narration:**

- `2:23.6` لنختبر ثلاثة سيناريوهات افتراضية.

### 2:28.1–2:41.2 · أ · إغلاق طريق

**Visuals:** 7-step sequence: original plan → Route 1 blocked → agents pile up at the closure → knowledge-graph excerpt (group uses route leads to gate) → orchestrator alert with cause → alternative route lights green and agents flow → comparison bars.

**Narration:**

- `2:28.1` الأول: إغلاق طريق.
- `2:30.2` يتراكم الحجاج عند البوابة،
- `2:33.1` فيرصد المنسّق الضغط،
- `2:35.3` ويقيّم توزيعهم على طريقٍ بديل.

### 2:41.2–2:55.0 · ب · تأخر مجموعات

**Visuals:** Gantt of group departure windows beside a bus-stop queue: buses late → window shifts and overlaps (red) → queue grows → graph excerpt (bus serves group scheduled at window) → alert → rescheduled windows (green) → comparison.

**Narration:**

- `2:41.2` الثاني: تأخر مجموعات.
- `2:43.6` تتأخر الحافلات،
- `2:45.3` فتتداخل مواعيد المجموعات التالية،
- `2:49.1` ويختبر المنسّق إعادة جدولتها.

### 2:55.0–3:11.4 · ج · ازدحام قرب الجمرات

**Visuals:** Three groups in one window converge on the Jamarat gates → density heat and queues → graph excerpt (schedule–group–gate–capacity) → alert → staggered windows across routes → comparison.

**Narration:**

- `2:55.0` الثالث: ازدحام قرب الجمرات.
- `2:58.0` تتداخل نوافذ التفويج فترتفع الكثافة،
- `3:01.9` فيقارن المنسّق بديلًا يوزع
- `3:04.8` المجموعات على أوقات ومسارات أخرى.

### 3:11.4–3:31.5 · الأثر النهائي · Final impact

**Visuals:** Calm green flows; "from reactive to proactive"; five benefits; decision-support disclaimer; logo, tagline, credits.

**Narration:**

- `3:11.4` منسك لا يدير الحجاج،
- `3:13.6` ولا يحل محل الجهات المختصة،
- `3:16.6` بل يمنحها رؤيةً مسبقة:
- `3:19.0` من ردّ الفعل،
- `3:20.4` إلى التخطيط الاستباقي.
- `3:23.1` منسك… نُحاكي اليوم،
- `3:25.0` من أجل حجٍّ أكثر أمانًا غدًا.

## Sound

Original procedural score (ambient pads in D minor, soft pulse and plucked arpeggio during the technical sections, whooshes on scene changes, soft alert tones on detected risks, low impact on the logo). Music is ducked automatically under the narration; final loudness about −14 LUFS.

## Voice

Arabic (MSA) narration synthesised with an offline neural voice (Piper “Kareem”, ar_JO) from fully diacritised text, then EQ, compression and loudness-normalised. For a final competition version, the same script and timings can be re-recorded by a human narrator and dropped onto the video without re-rendering the visuals.
