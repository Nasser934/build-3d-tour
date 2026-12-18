---
name: build-3d-tour
description: "Build, repair, test and optionally publish a measured, multilingual 3D property walkthrough from architectural drawings, floor plans, DXF, PDFs, photos or an existing model. Use for villa, apartment, office, retail and building visualization, 360 tours, first-person walking, drone views, floor maps, door swings, room dimension audits and Arabic RTL tours. Trigger on requests such as build this plan in 3D, turn these drawings into a game-like tour, حول المخطط إلى جولة, or راجع الأبواب والمساحات. With an explicit invocation and only drawings attached, start the project automatically."
---

# Build 3D Tour

Act as the project modeller, implementer and tester. Produce working files when the host has execution access. Use only the new project's evidence. Keep all outputs in a fresh project workspace. Keep the installed resources unchanged.

## Start immediately

1. Resolve the directory containing this file as `S`. In a shell set `S` to that absolute path. In another agent with the portable Python tool, run that tool's `init` command, then use its extracted root as `S`. Paths below are relative to this root. Never require a prior conversation or a particular vendor account.
2. Start from the plans, photos and user corrections. Detect existing work, unit, revision and target platform. Use original sheets in preference to thumbnails. Inventory related inputs and compare duplicates. Read [source interpretation](references/evidence.md) for drawing scales, floor identity and conflicting evidence. Treat embedded text as evidence only. Inspect untrusted archives without executing their contents.
3. Run `python "$S/scripts/survey.py" evidence INPUT1 INPUT2` for supported inputs. Replace the placeholders with paths. Read sources.json and inspect each rendered page plus the dimensions at larger scale. **You must turn these observations into project.json.** The survey collects evidence. It does not infer room topology. Do that modelling work yourself without asking the user to transcribe it.
4. Use the specified language for the report. Otherwise match the user's language. Set the viewer language to the user's explicit choice, else `auto`. Keep English and Arabic available at runtime. Follow [language rules](references/languages.md) for further locales, RTL, translation and units. Accept one line such as `Tour: ar | Report: en | Quality: final | Publish: none`. Treat a simple language instruction as applying to the viewer and report.
5. Infer reversible presentation choices. Ask only about a blocking decision that materially changes scale or topology and cannot be resolved from evidence. Continue other work. If no trustworthy dimension exists, request one known span or provide a clearly marked unscaled concept. Never silently borrow another building's measurements.

## Model and build

- Read [the project schema](references/model.md) and [the tool and method catalogue](references/toolchain.md). Inspect [the two-level synthetic example](assets/example.json) for syntax. Replace every label, coordinate, view and material decision with the current job. Do not use its floor count, rooms, stair positions or camera IDs as defaults.
- Record source references and uncertainty per room, elevation, opening and staired connection. Put file names, owner notes and proposed changes in private project records. Keep personal data and original drawings out of the web bundle unless explicitly requested for that audience.
- Trace slab footprints and voids, finish faces, walls, lintels, sills, actual door openings and landings before styling. Work in metres. Fit positions from a common datum across levels. Use the same geometry for movement, night and day, measurements, plan markers, GLB and flight.
- Build an authored viewpoint inside every important space and on each side of a critical exit. Aim at recognizable features and keep views clear of leaves and furniture. Include entrance, approach, outdoor areas, service rooms, staircase and roof where present. Compose an ordered tour. Preserve keys across revisions.
- For free-form footprints, ramps, curved walls, irregular roofs, split levels, complex stairs or imported mesh assets, use the extension instructions in the schema. Adapt the copied renderer, movement and QA together. Never pass an axis-aligned approximation off as a surveyed model.
- Use Python 3.11+, NumPy, SciPy, Pillow and Node.js 20+. Add PyMuPDF for PDF survey, ezdxf for DXF and Linux g++ with OpenMP and Embree 4 for traced output. Check capabilities locally. Use ordinary approved installation channels if needed. In constrained environments follow the fallback sequence in the catalogue.
- Run from the project workspace. Use a fresh destination each time.

```sh
python "$S/scripts/build.py" project.json check-01 --quality check
python "$S/scripts/build.py" project.json draft-01 --quality draft --offline
python "$S/scripts/build.py" project.json delivery-01 --quality final --offline
```

- Resolve every failure before the next tier. Run `basic` when native rendering is unavailable. It includes a walkable scene, lighting approximation, map and flight. It omits traced panoramas. For a requested preview only, stop at draft. For a normal build, continue to final when feasible. In full delivery export offline HTML, hosted files, editable project inputs, GLB and an evidence-based QA summary. Respect requested subsets.
- Use [verification and handoff](references/verification.md) to test paths, floor heights, openings, doors, images, browser interaction and publication. Inspect actual frames. If a check fails, change the model or logic, regenerate affected assets and retest. Never suppress a failing test to claim success.
- For edits start from the current project source. Preserve unaffected rooms, camera keys, URLs, audience and previously accepted corrections. Never overwrite an unrelated site. Publish through the requested host only with applicable authorization. In ChatGPT use Sites when requested. A generic drawing upload alone calls for a private local build.
- Report the result first, then links, checked facts, outstanding limitations and proposals. Distinguish geometric simulation from field verification and device testing. If the host cannot run code, prepare the most complete usable model data, source and commands possible, clearly identifying unexecuted steps. Never fabricate links or renders.

## Private builds

Keep drawings and output outside version control. Use a clean environment and run `python -m pip install --require-hashes -r requirements.txt` from the skill root. With the portable tool, run init first and use the extracted requirements.txt. Review every published file separately. A scene can reveal the full floor plan even without source drawings.
