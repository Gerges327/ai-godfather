<p align="center">
  <img src="assets/banner.png" alt="AI Godfather" width="100%">
</p>

<p align="center">
  <a href="https://github.com/Gerges327/ai-godfather/actions/workflows/check.yml"><img alt="Checks" src="https://github.com/Gerges327/ai-godfather/actions/workflows/check.yml/badge.svg"></a>
  <a href="https://github.com/Gerges327/ai-godfather/releases/latest"><img alt="Release" src="https://img.shields.io/github/v/release/Gerges327/ai-godfather?color=deb15c"></a>
  <a href="LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-4ade80"></a>
</p>

<div dir="rtl">

<p align="center">
  <b>عمرك ما استخدمت AI؟ قول بس عايز تعمل إيه. AI Godfather بيختارلك الإعدادات، ويعمل الشغل معاك خطوة بخطوة، ولو حاجة لازم تتعمل برّه الشات يقولك تروح فين بالظبط، لحد ما الشغل يخلص.</b><br>
  مجاني ومفتوح المصدر، بأي لغة، وبأقل استهلاك من الليميت بتاعك.
</p>

<p align="center">
  <a href="README.md">English</a>
</p>

## التثبيت في دقيقة

**تثبيت واحد لكل حاجة: الشات وCowork وClaude Code.**

1. افتح [**Customize > Plugins**](https://claude.ai/customize/plugins) في claude.ai أو تطبيق Claude على الكمبيوتر.
2. دوس **Add > Add marketplace** واكتب `Gerges327/ai-godfather`.
3. ضيف **AI Godfather**، وشغّل **Sync automatically** للـ marketplace عشان التحديثات توصلك لوحدها.

**عشان تستخدمه، لازم تناديه باسمه.** مش هيظهر في باقي الشاتات بتوعك:
- على الويب والكمبيوتر: اكتب <code dir="ltr">/ai-godfather</code> واختاره، وبعدين اكتب طلبك.
- على الموبايل (مفيهوش قايمة /): ابدأ رسالتك بـ **AI Godfather**، زي: *"AI Godfather، ساعدني أعمل CV"*.

بيتحفظ على حسابك، فمش محتاج تثبّته تاني في كل تطبيق ([إزاي الـ plugins بتشتغل](https://claude.com/docs/plugins/overview)).

| فين | بتاخد إيه |
|---|---|
| **الشات** (ويب، كمبيوتر، موبايل) | المدرّب |
| **Cowork** | المدرّب |
| **Claude Code** (الترمينال، وتبويب Code في تطبيق الكمبيوتر، وVS Code) | المدرّب. ولو ضفت كمان **AI Godfather Bar** هتاخد بار الاستهلاك وزراير الاقتراحات وLean لتوفير التوكنز |

البار وLean في plugin لوحده اسمه **AI Godfather Bar**، لأنهم معمولين كـ mod، والـ mod بيظهر في Claude Code بس، والشات بيتجاهل الـ hooks ([المصدر](https://claude.com/docs/plugins/platform-support)). وفصلناهم عشان المدرّب يفضل من غير hooks، فمفيش حاجة تقفله في أي مكان. في Claude Code: <code dir="ltr">/plugin install ai-godfather-bar --marketplace Gerges327/ai-godfather</code>. ولو عايز بار استهلاك على claude.ai، ضيف إضافة المتصفح (تحت).

### التحديثات

النسخ الجديدة بتوصلك من غير ما تثبّت تاني:
- **لو ضفته من claude.ai (الطريقة المفضّلة):** شغّل **Sync automatically** مرة واحدة من Customize > Plugins للـ marketplace ده، أو دوس **Check for updates**. وClaude Code بياخد النسخة الجديدة أول ما يفتح.
- **لو ثبّته في Claude Code بـ <code dir="ltr">/plugin</code>:** التحديث التلقائي مقفول من الأول للـ marketplaces اللي مش تبع Anthropic. شغّله مرة واحدة: <code dir="ltr">/plugin</code> > **Marketplaces** > ai-godfather > **Enable auto-update**.

<details>
<summary><b>بتستخدم Claude Code بس؟ أو مش لاقي Add marketplace؟</b></summary>

**Claude Code بس:**

```
/plugin install ai-godfather --marketplace Gerges327/ai-godfather
/plugin install ai-godfather-bar --marketplace Gerges327/ai-godfather
```

الأول هو المدرّب، والتاني البار وLean.

وافق، واختار **Install for you**، ولو طلب <code dir="ltr">/reload-plugins</code> اكتبها. الإصدارات القديمة: <code dir="ltr">/plugin marketplace add Gerges327/ai-godfather</code> وبعدين <code dir="ltr">/plugin install ai-godfather@ai-godfather</code> و<code dir="ltr">/plugin install ai-godfather-bar@ai-godfather</code>. البار وLean محتاجين 2.1.287 أو أحدث (`claude update`). وعشان التحديثات توصلك لوحدها: <code dir="ltr">/plugin</code> > **Marketplaces** > ai-godfather > **Enable auto-update**.

**مش لاقي Add marketplace:** نزّل `ai-godfather-plugin.zip` من [آخر نسخة](https://github.com/Gerges327/ai-godfather/releases/latest) واستخدم **Customize > Plugins > Add > Upload plugin**.

استخدم طريقة واحدة بس لكل حساب، عشان ما يبقاش عندك نسختين. والمدرّب بيتأكد من ده قبل ما يعرض يثبّت أي حاجة.

</details>

## بيشتغل إزاي

إنت تقول عايز تعمل إيه. المدرّب يسألك سؤال أو اتنين بس عن الحاجات اللي إنت بس اللي تعرفها، ويختارلك الإعدادات. ولو الشغل ينفع يتعمل في الشات، وده أغلب الحاجات، **بيعمله بنفسه على طول**. ولو لازم يتعمل في مكان تاني، زي ملفات على جهازك أو كود أو أداة صور، بيقولك تروح فين وتلزق إيه.

بعد كل خطوة يسألك: كده تمام؟ لو تمام يكمّل للي بعدها، ولو محتاجة تظبيط يصلّحها. وهكذا لحد ما يطلعلك الشغل خلصان، سواء ملف أو مستند أو عرض تقديمي.

## بيعمل إيه

| بتقول | AI Godfather |
|---|---|
| "عايز أعمل [أي حاجة]: CV، عرض تقديمي، لوجو، سكريبت فيديو، خطة بيزنس..." | **اعملها معايا**: سؤال واحد، وبعدين يختار الإعدادات ويعمل الشغل بنفسه في الشات، ويراجع معاك كل خطوة لحد ما تخلص. والأهداف الكبيرة ليها كارت تقدّم تكمّل بيه بعدين |
| "كنا وقفنا فين؟" | **يكمّل** من كارت التقدّم، من الخطوة اللي عليها الدور بالظبط |
| "Claude يقدر يعمل صور / فيديو؟" | **يقدر ولا لأ؟**: إجابة واضحة، وأحسن طريقة أو أحسن بديل |
| "الشات ولا Cowork ولا Code؟ وأنهي موديل؟" | **اختيار سريع**: إجابة واحدة بسببها، وتدوس على إيه، وإمتى تغيّر |
| "اكتبلي برومبت لـ..." | **مدرّب البرومبت**: برومبت جاهز تلزقه، مبني على [دليل Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/be-clear-and-direct) |
| "الرد ده صح؟" | **راجع الرد**: تتأكد من إيه، ومعاه برومبتات من [دليل Anthropic](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations) |
| "الرد مش اللي أنا عايزه" | **وجّهه**: الرسالة اللي تبعتها بالظبط، وتعدّل ولا تعيد ولا تبدأ من جديد |
| "عندي هدف كبير" | **خطّطها**: خطوات متقسمة بينك وبين Claude ([AI Fluency](https://www.anthropic.com/ai-fluency/overview)) |
| "علّمني Claude Code" | **معلّم Claude Code**: من التثبيت لحد البرومبتات الاحترافية، مرحلة مرحلة |
| "ليه الليميت بيخلص بسرعة؟" | **كشف**: أهم 3 أسباب، وأهم 3 حاجات تغيّرها |
| "الشات طوّل" | **ابدأ من جديد**: ملخص قصير تلزقه في شات جديد |
| "أشارك ده ولا لأ؟" | **خلّيك في الأمان**: إعدادات الخصوصية، والشات المخفي، والـ connectors، والمواضيع الحساسة |

**16 خطة جاهزة:** CV · مذاكرة · محتوى سوشيال · إيميل · مستندات · إكسيل وبيانات · مشروع صغير · تطبيق أو موقع · عرض تقديمي · لوجو أو بوستر · سكريبت فيديو · ترجمة · تحضير لمقابلة شغل · مذاكرة الأولاد (للأهل) · خطة بيزنس · تعلّم لغة.

**كل نصيحة ليها مصدر:** كل معلومة راجعة لصفحات Claude الرسمية ([المصادر](plugins/ai-godfather/skills/ai-godfather/references/sources.md))، والاختبارات بترفض أي نصيحة من غير مصدر. ومفيش أرقام متألفة زي "وفّر 80%".

## بار الاستهلاك وLean (في Claude Code، بـ AI Godfather Bar)

</div>

<p align="center"><img src="assets/usage-band.png" alt="شكل بار الاستهلاك فوق خانة الكتابة في Claude Code" width="100%"></p>

<div dir="rtl">

- **قدامك على طول:** حد الـ 5 ساعات وحد الأسبوع ومواعيد التجديد، وقد إيه الكونتكست مليان، وفاضل كام دقيقة للـ cache. أخضر تحت 60%، وأصفر تحت 85%، وأحمر بعد كده.
- **💡 الاقتراحات:** ضغطة واحدة بتحط برومبت جاهز في خانة الكتابة، ومفيش حاجة بتتبعت غير لما تدوس Enter. ولو عدّيت 80%، اقتراح "ابدأ من جديد" بيفتح لوحده.
- **Lean:** بيروح للأماكن اللي الاستهلاك بيروح فيها فعلًا، مش بس بيقصّر الكلام. الردود المختصرة على طريقة الـ caveman وفّرت حوالي 8.5% بس من توكنز الإخراج في مهام حقيقية ([JetBrains](https://blog.jetbrains.com/ai/2026/07/speak-to-ai-agents-like-cavemen-tosave-tokens/)).
  - زرار `▶ /compact` لما الكلام القديم اللي بيتبعت مع كل رسالة يكبر.
  - تنبيه قبل ما تغيّر الموديل وتضيّع الـ cache.
  - زرار `▶ /effort medium` لو سايب `max` على شغل عادي.
  - في وضع auto: بيقصّر نتايج الأوامر الضخمة، ويسيب الأخطاء، ويحفظ نسخة كاملة.

<code dir="ltr">/lean suggest</code> (الأساسي: اقتراحات بس) · <code dir="ltr">/lean auto</code> (كمان بيقصّر ويسأل) · <code dir="ltr">/lean off</code> · و<code dir="ltr">/meter</code> بيخفي البار. الاقتراحات بتظهر في الواجهة بس، وClaude مش بيقراها، فمش بتصرف توكنز.

### بار الاستهلاك على claude.ai (Chrome وEdge)

1. نزّل `usage-bar-extension.zip` من [آخر نسخة](https://github.com/Gerges327/ai-godfather/releases/latest) وفك الضغط.
2. افتح `chrome://extensions` وشغّل **Developer mode**.
3. دوس **Load unpacked** واختار الفولدر، وافتح claude.ai.

بيقرا نفس أرقام Settings > Usage من حسابك، ومفيش أي حاجة بتطلع برّه المتصفح. Chrome بيسمح بالتثبيت بضغطة واحدة بس من Chrome Web Store ([المصدر](https://developer.chrome.com/docs/extensions/how-to/distribute))، ولحد ما الإضافة تتنشر هناك، Load unpacked هو الطريق. وللموبايل فيه [تطبيقات widget من برّه Anthropic](plugins/ai-godfather/skills/ai-godfather/references/usage-bar.md#phone-home-screen-widgets-third-party).

## جرّبه

> <code dir="ltr">/ai-godfather</code> أنا جديد على Claude وعايز أعمل CV. أبدأ منين؟

> AI Godfather، عايز أعمل لوجو لمحل الحلويات بتاعي

> <code dir="ltr">/ai-godfather</code> علّمني Claude Code، أنا عمري ما استخدمت الترمينال

## أسئلة شائعة

<details>
<summary><b>بيصرف استهلاك زيادة؟</b></summary>

حوالي 130 توكن في كل جلسة لوصف السكيل (الرقم ده من `claude plugin details` في Claude Code نفسه). التعليمات الطويلة مش بتتحمّل غير لما تستخدمه، وردوده قصيرة. والبار واقتراحات Lean مش بيصرفوا حاجة، لأن Claude مش بيشوفهم.
</details>

<details>
<summary><b>بياناتي بتروح لحد؟</b></summary>

لأ. كل حاجة بتشتغل في تطبيق Claude بتاعك وClaude Code والمتصفح بتاعك. الاستثناء الوحيد تنبيهات الموبايل بـ ntfy، ودي اختيارية ومش بتشتغل غير لو إنت ظبطتها. شوف [SECURITY.md](SECURITY.md).
</details>

<details>
<summary><b>ده تبع Anthropic؟</b></summary>

لأ. ده مشروع مجتمعي مجاني، مبني على توثيق Anthropic المنشور للناس.
</details>

## ساعد في المشروع

مش لازم تكون مبرمج. اختار [مهمة سهلة](https://github.com/Gerges327/ai-godfather/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22) وامشي على [دليل أول مساهمة في 10 دقايق](docs/first-contribution.ar.md)، كله من المتصفح. أكتر حاجات بتفرق: الترجمة، وتجارب المدرّب على جهازك، وخطط جديدة، ونصايح ليها مصدر.

## عن المشروع

عمله [Gerges](https://github.com/Gerges327)، اللي بيعلّم الناس يستخدموا Claude بالعربي. مشروع مجتمعي ومش تبع Anthropic. الرخصة [MIT](LICENSE).

</div>
