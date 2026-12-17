<div align="center">

<img src="logo.svg" width="180" alt="Build 3D Tour logo"/>

# 🏠 Build 3D Tour

### حوّل المخططات المعمارية إلى جولة ثلاثية الأبعاد قابلة للمشي — بمقاسات حقيقية، بالعربي والإنجليزي
### Turn architectural plans into a measured, walkable 3D tour — in Arabic & English

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](#-المتطلبات--requirements)
[![Node](https://img.shields.io/badge/Node.js-20%2B-339933?logo=node.js&logoColor=white)](#-المتطلبات--requirements)
[![Arabic RTL](https://img.shields.io/badge/Arabic-RTL%20ready-0ea5e9)](#-المزايا--features)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

[العربية](#-العربية) · [English](#-english) · [أمثلة](#-أمثلة--examples) · [البنية](#-بنية-المشروع--project-structure)

</div>

---

## 🇸🇦 العربية

**Build 3D Tour** مهارة (Skill) لوكلاء الذكاء الاصطناعي تبني وتصلح وتختبر جولة عقارية ثلاثية الأبعاد **مقاسة بالمتر** من المخططات المعمارية وملفات PDF وDXF والصور — فيلا، شقة، مكتب أو مبنى كامل. الناتج جولة تفاعلية تمشي فيها بنفسك: محطات داخل كل غرفة، طيران حر، خرائط أدوار، أبواب تُفتح، وفحص آلي للمسارات والأبواب والدرج قبل التسليم.

> جرّبتها على فيلا حقيقية (مخططات 3 أدوار): فحص المسارات نجح ذهاباً وإياباً عبر الدرجين، و21 فتحة باب عبرتها كلها بنجاح، بجودة Final وبانوراما 4096×2048.

### ✨ المزايا

| | |
|---|---|
| 📐 **مقاسات حقيقية** | كل شيء بالمتر من المخطط، مع تسجيل مصدر كل بُعد ودرجة عدم اليقين — لا تخمين صامت |
| 🚶 **مشي من منظور الشخص الأول** | WASD / عصا لمس، اصطدام بالجدران، محطات مؤلفة داخل كل مساحة مهمة |
| 🛩️ **طيران حر** | منظور جوي (Drone) فوق المبنى والأرض |
| 🌙 **نهار ومساء** | بانوراما متتبعة الأشعة (Ray-traced) بإضاءتين |
| 🗺️ **خرائط أدوار** | علامات محطات على مخطط كل دور |
| 🚪 **أبواب حقيقية** | فتحات وعلّاقات وعتبات، وفحص آلي لعبور كل باب |
| ✅ **تحقق قبل التسليم** | فحص مسارات (ذهاب وإياب عبر الدرج)، أبواب، ودخان — لا نجاح مزعوم |
| 🌐 **عربي RTL + إنجليزي** | واجهة وتقارير باللغتين، قابلة للتبديل أثناء التشغيل |
| 📦 **مخرجات متعددة** | HTML يعمل دون اتصال، ملفات استضافة، نموذج GLB، وملخص QA |
| 🤖 **مهارة وكيل** | `SKILL.md` جاهز للاستيراد في أي مساعد يدعم المهارات، ونسخة محمولة لبقية المساعدين |

### 🚀 التثبيت

**الطريقة 1 — معاينة فورية:** افتح `examples/PlanTour-Demo.html` في المتصفح (بيت بفناء، دورين، 5 محطات، عربي/إنجليزي).

**الطريقة 2 — كمهارة وكيل:** استورد مجلد `build-3d-tour` الذي يحتوي `SKILL.md` عبر آلية الاستيراد في مساعدك. عند ضيق حد الرفع، أبقِ `SKILL.md` و`agents` و`scripts` و`references` و`assets` معاً؛ مجلدا `portable` و`examples` اختياريان.

**الطريقة 3 — أي مساعد برمجة:** أرفق `portable/PlanTour.md` و`portable/PlanTour.py` مع مخططاتك، واطلب الجولة.

**الطريقة 4 — تشغيل محلي مباشر:**

```sh
python -m pip install -r requirements.txt
python scripts/test.py
python scripts/survey.py office-evidence examples/office/office.pdf
python scripts/build.py examples/office/project.json office-preview --quality basic --offline
# افتح office-preview/tour.html
```

### 💬 الاستخدام

اطلب من مساعدك بسطر واحد:

> ابنِ جولة تفاعلية كاملة من كل المخططات المرفقة. ابدأ بالعربية، خلِّ الإنجليزية قابلة للاختيار، اكتب التقرير بالعربية وبجودة Final. تحقق من الأبعاد والفتحات والدرج والطيران ومسارات المشي، وسجّل الافتراضات وسلّم محلياً.

أو بالصيغة المختصرة:

```text
Tour: ar | Report: ar | Quality: final | Publish: none
```

مستويات الجودة: `check` (فحص) ← `draft` (مسودة) ← `basic` (بدون بانوراما متتبعة) ← `final` (بانوراما 4096×2048). لا تنتقل لمستوى أعلى قبل حل فشل المستوى الحالي.

### 🧰 المتطلبات

- Python 3.10+ وNode.js 20+
- حزم Python: `numpy`، `scipy`، `Pillow`، `PyMuPDF` (مسح PDF)، `ezdxf` (DXF) — في `requirements.txt`
- للبانوراما المتتبعة (Final): Linux مع `g++` وOpenMP ومكتبة Embree 4 (`libembree4.so.4`)

### ⚠️ الحدود بصدق

الهندسة المدمجة تدعم جدراناً محورية ورقع أرضيات مستطيلة ودرجاً مستقيماً؛ المنحنيات والأسطح المائلة والدرج متعدد القلبات تحتاج توسعة في الهندسة وحلّال الاصطدام والخريطة والفحوص. الأبعاد من مخططات غير واضحة تحتاج مقياساً موثوقاً أو وسم «تقريبي» صريحاً. **المخرجات تصورات، ليست مسوحات معتمدة.**

---

## 🇬🇧 English

**Build 3D Tour** is an AI-agent skill that builds, repairs and tests a **metre-measured** 3D property walkthrough from architectural drawings, PDFs, DXF files and photos — a villa, apartment, office or whole building. The result is a tour you walk yourself: authored stations in every room, free flight, floor maps, opening doors, and automated path/door/stair verification before delivery.

> Field-tested on a real villa (3-floor plans): round-trip path checks passed across both stairs, all 21 door openings traversed successfully, at Final quality with 4096×2048 panoramas.

### ✨ Features

| | |
|---|---|
| 📐 **Real measurements** | Everything in metres from the drawings, each dimension sourced with uncertainty — no silent guessing |
| 🚶 **First-person walking** | WASD / touch stick, wall collision, authored viewpoints in every important space |
| 🛩️ **Free flight** | Drone view over the building and plot |
| 🌙 **Day & evening** | Ray-traced panoramas in two lighting moods |
| 🗺️ **Floor maps** | Station markers on every floor plan |
| 🚪 **Real doors** | Openings, lintels, sills — and an automated check that traverses every door |
| ✅ **Verified delivery** | Path round-trips (including stairs), door and smoke checks — never a claimed pass |
| 🌐 **Arabic RTL + English** | Bilingual viewer and reports, switchable at runtime |
| 📦 **Multiple outputs** | Offline HTML, hosted files, GLB model, evidence-based QA summary |
| 🤖 **Agent skill** | Ready-to-import `SKILL.md`, plus a portable edition for other assistants |

### 🚀 Install

**Option 1 — Instant preview:** open `examples/PlanTour-Demo.html` in a browser (courtyard house, two levels, five stations, Arabic/English).

**Option 2 — As an agent skill:** import the `build-3d-tour` folder containing `SKILL.md` through your host's supported workflow. Under strict upload limits keep `SKILL.md`, `agents`, `scripts`, `references` and `assets` together; `portable` and `examples` are optional.

**Option 3 — Any coding assistant:** attach `portable/PlanTour.md`, `portable/PlanTour.py` and your drawings together, then ask for the tour.

**Option 4 — Run locally:**

```sh
python -m pip install -r requirements.txt
python scripts/test.py
python scripts/survey.py office-evidence examples/office/office.pdf
python scripts/build.py examples/office/project.json office-preview --quality basic --offline
# open office-preview/tour.html
```

### 💬 Usage

One line to your assistant:

> Build a complete interactive tour from all attached plans. Start in Arabic, keep English selectable, write the report in Arabic and use final quality. Check the dimensions, openings, stairs, free flight and walking routes. Record assumptions and deliver locally.

Or the compact form:

```text
Tour: ar | Report: ar | Quality: final | Publish: none
```

Quality tiers: `check` → `draft` → `basic` (no traced panoramas) → `final` (4096×2048 panoramas). Resolve every failure before moving up a tier.

### 🧰 Requirements

- Python 3.10+ and Node.js 20+
- Python packages: `numpy`, `scipy`, `Pillow`, `PyMuPDF` (PDF survey), `ezdxf` (DXF) — see `requirements.txt`
- For traced panoramas (Final): Linux with `g++`, OpenMP and the Embree 4 runtime (`libembree4.so.4`)

### ⚠️ Honest limits

The bundled geometry supports axis-aligned walls, rectangular floor patches and straight stair runs. Curves, sloping surfaces and multi-flight stairs need extensions across geometry, collision, map and checks. Dimensions from unclear drawings need a reliable scale or an explicit approximation label. **Outputs are visualizations, not certified surveys.**

---

## 🗂️ بنية المشروع · Project structure

```text
build-3d-tour/
├── SKILL.md              # تعليمات المهارة للوكيل · Agent skill instructions
├── START-HERE.md         # ابدأ من هنا · Quick start
├── logo.svg              # الشعار · Logo
├── requirements.txt      # متطلبات Python · Python requirements
├── agents/openai.yaml    # تعريف الوكيل · Agent definition
├── scripts/              # survey · build · test
├── references/           # evidence · model · toolchain · verification · languages
├── assets/               # example.json · icon · kit (engine + studio)
├── portable/             # PlanTour.md + PlanTour.py لأي مساعد · for any assistant
└── examples/             # PlanTour-Demo.html · office (PDF + project.json)
```

## 📄 الرخصة · License

MIT — انظر [LICENSE](LICENSE). الأمثلة اصطناعية؛ مخططاتك ومخرجاتك تبقى ملكك وخاصة حتى تأذن بالمشاركة.
MIT — see [LICENSE](LICENSE). Examples are synthetic; your drawings and outputs stay yours and private until you authorize sharing.

<div align="center">

**صُنع ليُحوّل كل مخطط إلى مكان تمشي فيه 🏡 · Made to turn every plan into a place you can walk**

</div>
