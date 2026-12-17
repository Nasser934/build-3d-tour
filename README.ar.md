<div align="center" dir="rtl">

**العربية**　·　[English](README.md)

# Build 3D Tour

**امشِ في مخططك قبل ما يُبنى أول جدار.**

[تحميل المهارة](https://raw.githubusercontent.com/Nasser934/build-3d-tour/main/docs/build-3d-tour.zip)　·　[تحميل الجولة التفاعلية](https://raw.githubusercontent.com/Nasser934/build-3d-tour/main/examples/PlanTour-Demo.html)　·　[التثبيت](#التثبيت)　·　[التشغيل المحلي](#التشغيل-المحلي)

<img src="docs/cover.jpg" width="100%" alt="رسم هندسي يتحول إلى فيلا مضاءة بفناء داخلي ودرج وشجرة زيتون">

<sub>الغلاف تصوّر فني أنشأته أداة الصور في ChatGPT. اللقطات الثلاث أدناه من المحرك الفعلي.</sub>

</div>

<div dir="rtl">

تجمع **Build 3D Tour** بين مهارة تساعد الذكاء الاصطناعي على قراءة المخططات ومحرك يحوّل النموذج المُراجع بالمتر إلى جولة تفتحها في المتصفح. اصعد الدرج، وحلّق فوق السطح، وافحص مسار فتح الأبواب، وبدّل اللغة من مكانك.

## جرّب بيت الفناء

**[حمّل الجولة التفاعلية](https://raw.githubusercontent.com/Nasser934/build-3d-tour/main/examples/PlanTour-Demo.html)** · دوران · خمس محطات · نهار ومساء · 10.4 ميجابايت

احفظ الملف وافتحه بمتصفح حديث. إذا ظهر الكود، اختر «حفظ باسم» وأبقِ امتداد `.html`. تبدأ الجولة بالعربية، وتقدر تختار الإنجليزية من القائمة العلوية. ما تحتاج حساب أو تثبيت أدوات العرض.

| الصالة نهارًا | بهو الدرج | الصالة مساءً |
|:---:|:---:|:---:|
| [![الصالة في ضوء النهار](docs/day.jpg)](docs/day.jpg) | [![الدرج والدرابزين](docs/stairs.jpg)](docs/stairs.jpg) | [![نفس زاوية الصالة مساءً](docs/night.jpg)](docs/night.jpg) |

اختر **الصالة** من الخريطة. اضغط **N** وشاهد تغيّر الإضاءة من نفس الزاوية. اختر **المشي** واتجه إلى الردهة، ثم اضغط **T** وشاهد البيت من فوق وأنت تتحرك.

![رسوم متحركة لمسار المشي وقوس فتح الباب والتحليق فوق الأدوار](docs/flow-ar.svg)

| المهمة | لوحة المفاتيح | الجوال أو الفأرة |
|---|---|---|
| النظر والحركة | WASD وShift لزيادة السرعة | اسحب للنظر وحرّك العصا للمشي |
| التحليق | T للمنظور العلوي وE للارتفاع وQ للنزول | من فوق · ارتفاع · نزول |
| مراجعة المخطط | M | الخريطة ← فتحات الأبواب |
| ضبط الكاميرا | R للتوسيط وH لإخفاء الأزرار وإظهارها | توسيط |

## التثبيت

**[تحميل حزمة المهارة بحجم 66 كيلوبايت تقريبًا](https://raw.githubusercontent.com/Nasser934/build-3d-tour/main/docs/build-3d-tour.zip)** تشمل مجلد المهارة والمحرك والاختبارات وقائمة المتطلبات. راجع [التعليمات](SKILL.md) و[البرامج](scripts) قبل التثبيت. الجولة والأمثلة الكبيرة متاحة بشكل منفصل.

### Claude وChatGPT

- **[Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude)** — فعّل تشغيل الكود وإنشاء الملفات. افتح <bdi>Plugins → Add → Upload plugin</bdi> وارفع ملف ZIP. إذا ظهرت لك قائمة Customize، اتبع <bdi>Customize → Skills → + → Create skill → Upload a skill</bdi>. فعّل المهارة بعد رفعها.
- **[ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)** — إذا كانت الميزة متاحة في حسابك، افتح <bdi>Plugins → Skills → Add → Upload from your computer</bdi>. راجع نتيجة الفحص ثم اكتب `@` لاختيار المهارة.

### Claude Code وCodex وGemini CLI وGitHub Copilot

فك الضغط مرة واحدة في أحد المجلدات أدناه. تأكد أن نهاية المسار هي `build-3d-tour/SKILL.md`. يمكن للأدوات الثلاث الأخيرة مشاركة مجلد شخصي واحد.

| الأداة ودليلها الرسمي | لكل مشاريعك | لمشروع واحد | التشغيل |
|---|---|---|---|
| [Claude Code](https://code.claude.com/docs/en/skills) | `~/.claude/skills/` | `.claude/skills/` | `/build-3d-tour` |
| [Codex CLI وIDE](https://developers.openai.com/codex/skills/) | `~/.agents/skills/` | `.agents/skills/` | `/skills` أو `$build-3d-tour` |
| [Gemini CLI](https://geminicli.com/docs/cli/skills/) | `~/.agents/skills/` | `.gemini/skills/` | تحقق عبر `/skills list` ثم اكتب طلبك |
| [GitHub Copilot](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills) | `~/.agents/skills/` | `.github/skills/` | اطلب من الوكيل الداعم للمهارات استخدام Build 3D Tour |

في macOS أو Linux شغّل **أحد الأمرين** من مجلد التنزيلات.

</div>

```sh
# Claude Code
unzip -n build-3d-tour.zip -d "$HOME/.claude/skills"

# Codex, Gemini CLI or Copilot
unzip -n build-3d-tour.zip -d "$HOME/.agents/skills"
```

<div dir="rtl">

إذا ما ظهرت المهارة، افتح جلسة جديدة. التثبيت يضيف تعليمات المهارة والكود. بناء الجولة يحتاج أيضًا [بيئة التشغيل](#التشغيل-المحلي). بعض المنصات تقيّد تشغيل الأدوات، فإذا جهّز المساعد النموذج فقط، نزّل `project.json` وابنِ الجولة على جهازك.

**للمساعدات الأخرى** أرفق [PlanTour.md](portable/PlanTour.md) و[PlanTour.py](portable/PlanTour.py) مع المخططات. يحتاج المساعد صلاحية قراءة الملفات وتنفيذ الكود لإنتاج الجولة.

## أول مشروع لك

أرفق المخططات والمقاطع وصور الفتحات. إذا كان المقياس غير واضح، أضف طولًا معلومًا لأحد الجدران.

> استخدم Build 3D Tour لتحويل المخططات المرفقة إلى جولة بالعربية مع إمكانية التبديل للإنجليزية. قارن أبعاد الغرف بالمخطط، وافحص اتجاه فتح كل باب، وجرّب صعود الدرج ونزوله. وضّح الافتراضات وسلّمني نسخة محلية ونموذجًا قابلًا للتعديل.

</div>

```text
Tour: ar | Report: ar | Quality: draft | Publish: none
```

<div dir="rtl">

تجمع أداة القراءة صفحات PDF ونصوصها وعناصر DXF وبيانات الصور. **يفسّر المساعد هذه الأدلة** ويكتب [ملف النموذج](references/model.md). قارن [مخطط المكتب](examples/office/office.pdf) مع [النموذج](examples/office/project.json). يعادل عرض الفتحة في الرسم 1.10 م، بينما البعد المكتوب 1.00 م. اعتمد النموذج البعد المكتوب ووثّق كيف قُدّر موضع الفتحة.

## التشغيل المحلي

تحتاج إلى **Python 3.10 أو أحدث** و**Node.js 20 أو أحدث** وGit. الأوامر التالية لبيئة سطر أوامر متوافقة مع POSIX، وتستخدم المستودع الكامل مع المثالين.

</div>

```sh
git clone https://github.com/Nasser934/build-3d-tour.git
cd build-3d-tour
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python scripts/test.py
python scripts/survey.py office-evidence examples/office/office.pdf
python scripts/build.py examples/office/project.json office-preview --quality basic --offline
```

<div dir="rtl">

افتح `office-preview/tour.html`. اختر مجلد إخراج جديدًا لكل محاولة. على Windows فعّل البيئة في PowerShell بالأمر `.venv\Scripts\Activate.ps1`.

| الجودة | النتيجة | تحتاج محرك تتبع الأشعة |
|---|---|---|
| `check` | فحص هندسة النموذج والأبعاد والأبواب والمسارات | لا |
| `basic` | مشي وتحليق وخرائط وإضاءة تقريبية وملف GLB | لا |
| `draft` | يضيف بانوراما للمراجعة بدقة 1024 × 512 | نعم |
| `final` | بانوراما بدقة 4096 × 2048 لكل حالة إضاءة | نعم |

لتتبّع الأشعة استخدم Linux مع **g++** و**OpenMP** و**Embree 4** بمكتبة `libembree4.so.4`. تثبَّت هذه الأدوات على النظام بشكل منفصل. الجولة القابلة للتحميل تستخدم جودة المعاينة. لبناء بيت الفناء بالدقة الكاملة شغّل هذا الأمر من مجلد المستودع.

</div>

```sh
python scripts/build.py assets/example.json house-final --quality final --language ar --offline
```

<div dir="rtl">

**التسليم** · افتح `tour.html` دون اتصال، أو استخدم `scene.glb` لنقل المجسم. للنشر على استضافة ثابتة ارفع محتويات `dist/` فقط. احتفظ بالمخططات وملف النموذج وتقرير القياسات بشكل خاص. يستخدم العارض WebGL 2 مع بديل أخف عبر Canvas.

## حدود الفحص

يفحص البرنامج مسار ضلفة الباب كل درجة مقابل العوائق المسجّلة، ويختبر المرور من الجهتين. يعرض المحرك الضلفة ثابتة في وضع الفتح، والرسم المتحرك أعلاه يشرح الفحص. ويتحقق اختبار المسارات من إمكانية الوصول للمحطات داخل النموذج. تبقى مراجعة الأبعاد في الموقع ضرورية قبل التنفيذ.

يدعم المحرك الأساسي جدرانًا موازية لمحاور المخطط ومساحات أرضية مستطيلة ودرجًا مستقيمًا. تحتاج الجدران المنحنية والأسطح المائلة والدرج متعدد الاتجاهات إلى تطوير إضافي. دقة القياس تعتمد على جودة المخطط.

[قراءة المخططات](references/evidence.md) · [بنية النموذج](references/model.md) · [اللغات](references/languages.md) · [الأدوات](references/toolchain.md) · [الاختبارات](references/verification.md)

---

[رخصة MIT](LICENSE)　·　[English](README.md)　·　[بداية الصفحة](#build-3d-tour)

</div>
