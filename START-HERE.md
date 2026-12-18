# Build 3D Tour

## Choose one way to start

- **Preview the result** — Open examples/PlanTour-Demo.html in a browser with JavaScript enabled. The courtyard house has two levels and five stations with day and evening panoramas. Use the language selector to switch between Arabic and English. Walk with WASD or the stick. Top opens free flight. Use E and Q for height and R to reset.
- **Use a skill-aware assistant** — Import the build-3d-tour folder containing SKILL.md through the host's supported workflow. If a host has a strict upload limit, keep SKILL.md, agents, scripts, references and assets together. The portable and examples folders are optional.
- **Use another coding assistant** — Attach portable/PlanTour.md, portable/PlanTour.py and your drawings together. The assistant must be able to read plans and run code to deliver a rendered tour. For a text-only assistant, request an editable project model and instructions. Keep source drawings and outputs private until sharing is authorized.

## First request

> Build a complete interactive tour from all attached plans. Start in Arabic, keep English selectable, write the report in Arabic and use final quality. Check the dimensions, openings, stairs, free flight and walking routes. Record assumptions and deliver locally.

Choose `Tour: auto | Report: en | Quality: draft | Publish: none` for a lighter first pass. Further viewer languages need translated dictionaries and labels. See references/languages.md.

## Local check

In a clean Python 3.11+ environment with Node.js 20+ available, run these commands from this folder. Use new output names for each run.

```sh
python -m pip install --require-hashes -r requirements.txt
python scripts/test.py
python scripts/survey.py office-evidence examples/office/office.pdf
python scripts/build.py examples/office/project.json office-preview --quality basic --offline
```

Open office-preview/tour.html. Compare examples/office/office.pdf with its editable project.json to see how the written room dimensions, the passage and design assumptions are recorded. For your own project, the assistant interprets the survey evidence and prepares a new model. Do not reuse example coordinates. Keep the original sheets for review.

For a traced build use Linux with g++, OpenMP and the Embree 4 runtime providing libembree4.so.4. These system components are separate from the Python requirements.

```sh
python scripts/build.py assets/example.json house-preview --quality draft --language ar --offline
```

Use final for 4096 × 2048 panoramas. The basic profile skips traced panoramas. Only dist is intended for authorized web hosting. Keep the source model, test output and evidence in your private workspace.

## Limits

The bundled geometry supports axis-aligned walls, rectangular floor patches and straight stair runs. Curves, sloping surfaces and multi-flight stairs need extensions in the geometry, collision solver, map and checks. Read references/model.md and references/verification.md before adapting the engine. Dimensions from unclear drawings need a reliable scale or an explicit approximation label. These outputs are visualizations, not certified surveys.

SHA256SUMS.txt lists all other files in this release. Both examples are synthetic.
