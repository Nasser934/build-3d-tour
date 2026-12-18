---
name: plan-tour
description: Build, inspect and deliver interactive 3D tours from the attached floor plans. Activate for architectural drawings, villa walkthroughs, 360 views, room and door audits, free flight, bilingual property presentations and revisions to an existing tour.
---

# PlanTour • Cross-platform agent guide

**Start when the user attaches plans and invokes this guide.** Carry out the modelling, rendering, tests and handoff. Work from the attached building alone. A sample scene is a syntax reference. Deliver the user's actual project. Keep existing work intact.

For a tool-enabled assistant, attach this guide, PlanTour.py and the plans together. For a host that reads folder-based instructions, put this guide in a new folder as SKILL.md with PlanTour.py beside it. Select the guide once and attach the next project's drawings in a fresh workspace. For a text-only assistant, paste this guide and provide readable evidence. Produce the model data and an execution recipe and mark all unrun steps.

Example request

> Turn the attached plans into a complete interactive tour. Start in Arabic with an English option. Write the measurement review in English. Keep delivery local.

## Preferences

| Option | Default | Supported choices |
|---|---|---|
| Tour | auto | ar, en, or an added translation |
| Report | User's language | Any language the agent can write |
| Quality | final when available | check, basic, draft, final |
| Publish | none | Explicitly authorized destination and audience |
| Style | Match evidence | Record creative choices as proposals |

Allow natural language. One language choice applies to the report and initial viewer unless specified separately. Keep the viewer switch accessible. If the user supplies no preferences, proceed. Ask a single focused question only when an unresolved scale or layout ambiguity materially changes the build. Continue independent work.

## Run sequence

The current directory must contain the portable tool. Use quoted paths for filenames. Create a new folder for each output. Python 3.11 or newer, NumPy, Pillow, SciPy and Node.js 20 or newer support basic builds. Add PyMuPDF for PDF and ezdxf for CAD intake. Traced profiles use Linux, g++, OpenMP and libembree4.so.4. Check local availability and permissions. The kit includes source code and installs no dependencies by itself.

1. **Inspect the material.** Run the following with the actual input paths. The last command tests the generator independently of the client files.

```sh
python PlanTour.py init engine
python PlanTour.py survey evidence "plans.pdf" "building.dxf" "entry.jpg"
python PlanTour.py test
```

2. **Interpret the drawings yourself.** Read the manifest, inspect original views, cross-check dimensions and build the editable project.json. Survey extracts evidence only. Trace every level and resolve contradictions as described below. Use engine/assets/example.json for field syntax. Keep a private register of original label, source sheet, observation, confidence, model value and decision. Never guess units from a familiar room. If scale is unavailable, mark the model unscaled and withhold metric claims.
3. **Build the circulation before furnishing.** Reconcile floors and stairs from a fixed datum. Place the entrance and each camera along an actual walkable route, including balconies and service areas. Preserve confirmed changes such as a bedroom opening onto a terrace. Place structural and visual details separately. Keep an unobstructed path. Compare each approach to the relevant photograph or video frame.
4. **Run the following in order.** Replace ar with the chosen viewer language or auto. Correct and retest each failed tier in a fresh folder. On systems lacking the native renderer, select basic instead of draft and final. Report the missing traced panoramas. The portable command builds a self-contained HTML file automatically for all rendering profiles.

```sh
python PlanTour.py build project.json audit-01 --quality check
python PlanTour.py build project.json preview-01 --quality draft --language ar
python PlanTour.py build project.json release-01 --quality final --language ar
```

5. **Extend the engine for unusual projects.** The portable command uses its embedded copy. When editing code, use the extracted tree throughout instead. Run the following from the workspace and rerun the acceptance checks against that same tree.

```sh
python engine/scripts/test.py
python engine/scripts/build.py project.json custom-01 --quality final --language ar --offline
```

6. **Review the result.** Inspect all day and evening images and the browser. Test both directions of every door, the stair climb and descent, free overhead movement, map targets, switching languages, mobile layout, keyboard input, automatic tour ending and recovery. Compare the export against the evidence register. Separate tests you actually performed from suggested tests.
7. **Return the files.** Supply tour.html for local use, scene.glb for model exchange, the editable project plus any engine changes, and a short report in the chosen language. Keep evidence out of the public bundle. Only deploy the contents of dist when authorized. Check the exact address and audience before sharing it.

## If the assistant cannot run Python

Use the following technical appendices as the modelling specification. Return a valid JSON description with source annotations and unresolved decisions. If a web code environment is available, generate a compatible renderer, collision solver, maps and language switch there. Identify unsupported output types and test status explicitly. A plain prompt cannot grant file access, rendering capacity or hosting credentials.

## Technical appendices

All paths in the following notes refer to the extracted engine directory. In shell examples set S to its absolute path. The catalogue separates tools included in the kit from alternatives for other hosts.

## From supplied drawings to a buildable model

### Survey and decisions

1. Make a private manifest of relative names, SHA-256 hashes, file sizes, revisions, duplicate groups, drawing numbers, units and level names. Keep originals read-only. Reject archive traversal, links, oversized expansion and executables. Read every relevant sheet, not just the first thumbnail. For an existing tour, identify the current live source and preserve rollback information.
2. Use scripts/survey.py for PDF pages, word boxes, path counts, raster metadata and DXF model space. Review evidence/sources.json. Missing dependencies, unsupported formats or unreadable files require follow-up. Open the source through a capable viewer if extraction drops line work. Inspect sheet margins, revisions, orientation arrows, dimension chains, elevations and sections. If the title block or schedule is too small, render a crop in PyMuPDF using page coordinates, e.g. page.get_pixmap(matrix=fitz.Matrix(6,6),clip=fitz.Rect(x0,y0,x1,y1)). Redact personal information before any authorized publication.
3. For DXF check INSUNITS, block inserts, nested transformations, LWPOLYLINE bulges, arcs, text overrides, dimensions, references, frozen layers and paper space. Preserve layer semantics for walls, apertures, fixtures and circulation. Use a trusted converter for native DWG or a native BIM tool for RVT. Prefer IFC object placement and openings where provided. For SKP use a supported exporter if available. An archive thumbnail or a group bounding box is insufficient to confirm door direction. Compare supplied neutral GLB/OBJ and Blender sources to the sheets before adopting their scale.
4. For scanned drawings deskew, inspect resolution and rectify perspective using coplanar anchors. Use OCR as a candidate list. Confirm decimals, thousand separators, Arabic digits, unit symbols and similar glyphs visually. A phone photo supports appearance, finish, hinge side and sightline. A single oblique photograph rarely establishes depth.
5. For reference video or a linked tour, inspect the complete accessible timeline or stations in order, then record coverage gaps, camera pose, sightlines and transitions. Use browser or video inspection when available. Use only authorized sources. Never promise complete review from a preview or reconstruct protected content from a blocked link.

### Metric reconciliation

Use written dimensions, verified as-built corrections and level schedules. Prefer a credible as-built observation for a confirmed change. Keep a discrepancy log when sources differ. Distinguish the proposed, designed, constructed and assumed states. For example, if the sheet shows a window but the owner confirms direct roof access, model an aperture and walkable threshold. Infer the operating type only when necessary and label that choice.

For each distinct plan viewport compute scale separately. Convert 361 cm to 3.61 m, 3610 mm to 3.61 m. After rectification a 4.00 m span across 800 reference pixels yields 0.005 m per pixel. Test an independent horizontal and vertical span. Record residuals. A discrepancy exceeding drawing precision or about 1% is a reason to recheck perspective, annotation units and wall thickness. Avoid unrecorded nonuniform scaling. Align floors by two common anchors such as shaft corners plus a third independent point. Keep the same handedness. Describe stair side as seen from a specified position facing a specified landmark.

Use wall-face to wall-face clear dimensions for rooms. Track gross exterior, plot, net internal, covered, open and furniture-clear areas separately. Measure concave rooms by polygon area minus holes. Never equate their bounding boxes to floor area. Split open-plan zones with documented virtual edges, and retain the undivided total to prevent double counting. A bedroom swap is a layout error even if dimensions happen to match. Recheck orientation, private versus shared bathrooms, dressing space, staff access, service rooms, all terraces and garden links.

### Passes

First build scale, structural envelope, openings, core, clearances and walkable ground. Then align recesses, façade steps, windows, sill heights, glazing divisions, handles, reveals, shade, lights, paving, fences, planting and vehicles to the supplied elevations. Dress the interior last. Use generous sightlines, distinct beds and textiles, believable seating, counter heights, refrigerator, oven, hood, recessed basins, drains, reflective surfaces and showers where specified. Fit accessories to actual floor space. Keep paths along doors free. Record proposed décor separately. Compare an eye-level entrance, every room, stair approach, each landing and an aerial angle against references. Fix discrepancies in geometry and rerender before tuning field of view.

## Project input contract

Start with the supplied example for syntax. Replace all design data. Provide UTF-8 JSON without comments. Keep the source model in the private workspace. Coordinates are in metres.

### Coordinates and floors

Use X to the right across the frontage, Y toward the rear, Z upward. Convert a top-left drawing origin by flipping image Y once. Preserve actual orientation and north as metadata. Normalize units only after confirmation. Put the first slab at Z = 0. Recenter near the origin. The packed high-detail format allows a range of ±63.99 m relative to [0,8,3] on each axis. Subdivide large sites or adapt encoding, decoder, bounds and tests together. Use sector-local collision grids for large projects.

- Root fields include `title` as localized text, `units` equal to `m`, `language`, optional `languages`, ordered `levels`, `stairs` and private `notes`. Use localized strings such as `{"en":"Office","ar":"المكتب"}` on every visible label. Use simple unique camera keys. Reserve `air` for direct flight.
- Each level contains `name`, finished-floor elevation `z`, clear wall `height`, `slabs`, optional `roofs`, `walls`, `rooms`, `items` and `views`. Use ascending Z. The supplied wall kit accepts heights from 2.46 to under 12 m. Adapt lintels for other heights.
- A slab or roof is [xmin,ymin,xmax,ymax]. Use several adjoining rectangles to form L shapes or leave stair/shaft voids. Include all walkable outdoor surfaces, e.g. a porch beyond the front door. Avoid overlapping coplanar faces. Upper slabs extend 0.18 m below their datum. In the example Z above equals clear height plus that thickness. The upper slab closes the floor below. Use roofs only over otherwise uncovered indoor volumes. Leave terraces open. Add perimeter walls as low parapets.
- A room contains `name`, `rect` as the inner finished faces [left,front,right,rear], optional `size` as the two independent written clear dimensions in X,Y order, and `source` as drawing sheet, detail and evidence. Flag virtual or open sides through `open` as an array of edge indices, e.g. [2] for an open right side. Reserve this for real open zones. The check compares existing wall faces within 10 mm. A rectangular label is a nominal width × depth. Compute net polygon area separately for irregular spaces. Use `lit:false` outdoors. Optional `ceiling` values ring or cluster require 3.23 m clear height in this kit. Set `curtains:true` at level scope only where appropriate.

### Walls and openings

Encode each shared wall once, using increasing endpoints and a common centre line. A wall is [x1,y1,x2,y2,openings,exteriorSign,thickness,height]. Omit trailing fields for defaults [], 0, 0.15, floor clear height. For a vertical line use x1=x2, y2>y1. For a horizontal line use y1=y2, x2>x1. An exterior sign of +1 or -1 adds finish on the corresponding global normal axis (+X or -X on vertical lines, +Y or -Y on horizontal ones). Use 0 for interior partitions. Locate wall centres half a thickness outside clear room limits. Trim T junctions and avoid double returns.

Use absolute coordinate along the wall for each opening centre, increasing Y on vertical lines and X on horizontal ones. Sort from low to high. Width includes frame space. Encode exactly one of these.

- [centre,width,"door",hingeSign,swingSign] with optional sixth value "white". Hinge -1 means the low-coordinate jamb, +1 the high jamb. Swing +1 opens toward +X on vertical lines or +Y on horizontal ones. Use -1 for the opposite. Trace each arc from the plan. The kit renders a static 90° open leaf with hinge pins and handles. Use the actual angle in an extension if the survey shows a partial swing. Animated operation needs dynamic leaf geometry, obstruction checks and synchronized physics.
- [centre,width,"slide","+"] stacks the glazing toward the higher coordinate. Use "-" to stack toward the lower end. Keep half the opening unobstructed. A glazed door to a roof or garden must have a walkable surface beyond the threshold.
- [centre,width,"open"] makes a cased passage. Use only where supported. [centre,width,"window",sill,head] makes a window, e.g. [3,1.5,"window",0.86,2.32]. Leaf heads default to 2.45 m. Adjust header, leaf and collision together when evidence differs.

### Cameras, assets and stairs

- Each entry in `views` is [key,localizedName,x,y,targetX,targetY,pitchDegrees,eyeHeight]. Last two default to -9° and 1.585 m above floor. Positive pitch looks up. A view must be on a clear slab. The list order defines station order by level. Bind names and dimensions to enclosing room rectangles. Use a room-centre map label if the viewpoint lies just beyond the threshold.
- Each `items` entry starts with [kind,x,y,...]. Rotation is in degrees about Z. For wall-mounted furniture at 0° the back is toward +Y and the front faces -Y. At +90° the front faces +X. Keep enough clearance at every turn. Choose intentional, varied materials. Colors are six hex digits without #.
- Supported tails include `sofa` [angle,length,color], `bed` [angle,width,color,styleNumber], `closet` [angle,length], `counter` [angle,length], `art` [angle,width], `tv` [angle,width], `sink` [angle,width], `wc` [angle], `shower` [angle], `coffee` [], `rug` [width,depth,color], `plant` [baseZ,scale], `tree` [height], `bush` [scale], `vehicle` [], `bollard` [], `light` [z,power,radius]. Style 1 is a principal bed, 2 or 4 a secondary bed. Inspect the geometry functions for defaults. Add actual appliances, canopies and façade reveals through box assemblies and custom functions.
- `box` [baseZ,width,depth,height,color,material,solid,angle] uses local Z and an optional final angle. Material ids are 0 plain, 1 plaster, 2 timber, 3 cloth, 4 rug, 5 exterior, 6 luminous, 7 glazing, 8 floor, 9 mirror, 10 metal, 11 art, 12 stone and 13 pavers. A light surface needs a real nearby light. Set solid false for high trim. Boxes use XY centre. Do not obstruct camera height accidentally.
- Each root stair connects the specified zero-based `level` to the next level, with `axis` [x0,y0,x1,y1] from first riser to upper exit, `width` and integer `steps`. Include landing room beyond each end. Cut the upper slab over the entire flight. Check rise, going, handrail and head clearance against actual sections. The supplied solver handles straight axis-aligned runs. For U or L stairs, implement ordered segments with per-segment rise and level landings, see verification. Never insert artificial storeys to hide a missing connector.

### Extension seam

For custom geometry work on a copy of assets/kit. Add local primitives to studio/model.py, using B, mesh, cyl, ball, rod, local and L. The current Y-up GLB conversion maps XYZ to X,Z,-Y. Update dist/physics.mjs and the shared plan payload for every walkable or solid change. Add polygon support to floors, tests and SVG in the same pass. The mesh alone cannot enforce collisions. Use imported neutral geometry through a validated transform and an independent simplified collision model. Keep adapters and source in the private project archive.

## Language selection

Write skill instructions and code identifiers in English. Accept any language in the request. Maintain three distinct settings.

- Report language defaults to the user's language. Generate the final handoff, QA and assumptions in that language.
- Viewer language may be auto, ar, en or an added locale. The viewer selects a supported URL lang parameter first, project preference second, browser language third, English last. Use --language ar or --language en to override the project. Test ?lang=ar and ?lang=en. Select the language using the on-screen control without reloading, losing camera pose or changing the building's handedness.
- Source labels remain verbatim in the private evidence. Give display labels distinct translations. Keep unit codes, proper names and dimension notation intact. Translate terms in context, e.g. majlis, family lounge, pantry, service terrace and roof annex.

Arabic and English ship in dist/tour.mjs. For another locale, translate every key in its English words dictionary and add the complete object under the project's languages field keyed by a BCP 47 language code. Add a label in the target language and dir equal to rtl or ltr. Add the same code on title, every floor, room and station. The renderer falls back to English for missing labels. A custom locale is complete only after detecting untranslated UI and verifying accented text or shaping. Never insert raw HTML in labels.

For RTL set document language and direction, mirror HUD alignment, isolate mixed Latin letters and numbers, keep plan direction and movement axes fixed, and test the longest place name on a narrow phone. Present dimensions with the multiplication sign and square metres. Check that controls remain reachable after resizing and language changes. Translate accessibility names as well as visible text.

## Tool and method catalogue

Use exact available capabilities and current documentation. Names describe roles and compatible tools. Never require the original account, copy credentials or assume a service is installed.

| Purpose | Tools and actions |
|---|---|
| Intake and recovery | ChatGPT Library search, list, read, find and authorized materialization or local project files. Retrieve the current revision. Use Python pathlib, hashlib, zipfile and tarfile to inspect content, compare inventories and recover the correct source. Keep private records outside dist. |
| Live inspection | Browser controls, DOM and accessibility snapshots, screenshots, browser console and phone-size iframes. Inspect the old experience before making claims. Use video inspection and FFmpeg or ffprobe for an authorized reference when available. |
| Drawings | PyMuPDF, Poppler pdfinfo, pdftotext and pdftoppm, Pillow, optional Tesseract with Arabic and English, ezdxf, IFC readers, model viewers, supported SketchUp export and Blender. Distinguish survey, geometric measurements and visual inference. |
| Inspection and editing | Shell or file APIs, Python, JavaScript, grep, diff, CSV, JSON, ImageMagick identify and montage for QA contact sheets. Use Node.js syntax checks, assert and file APIs. Store revisions and audit logs separately. |
| Procedural geometry | assets/kit/studio/model.py uses NumPy arrays, local coordinate frames, rounded boxes, spheres, cylinders, rods, mesh normals, UVs and reusable fixtures. Deterministic seeds keep baked and exported geometry aligned. It creates floor-aware solid rectangles, hinged leaves, sliders, portals, frames, handles, windows, lights, stairs and camera poses. |
| Surfaces | surfaces.py uses Pillow and SciPy ndimage with NumPy to generate timber, plaster, exterior texture, fabric, rugs, tile, marble, art and paving. Inspect tiling, seams, clipping, normal direction and texture coordinate scale at actual eye height. |
| Ray tracing | Linux x86-64, g++, OpenMP, Embree 4, ctypes, trace.cpp and bake.py. Build the shared library locally. The binding targets the Embree 4 ABI. Confirm ABI compatibility and use the official headers for other distributions. Bake shadow visibility, sky, ambient occlusion, bounce approximation, point lights, glass and reflections with separate day and night radiance arrays. Draft uses 24 rays and 1024 × 512. Final uses 192 day and 144 evening rays, four subpixel samples and 4096 × 2048 JPEG panoramas. |
| Web assets | export.py writes little-endian positions, normals, UVs and two light states into a compressed 20-byte vertex format and indexed material batches. bounds.py builds per-group bounding boxes for frustum rejection. glb.py emits a day-lit, Y-up, unlit GLB. It is a mesh exchange file. Archive the project JSON and generator for procedural edits. |
| Runtime | HTML, CSS and ES modules with WebGL 2 and GLSL ES 3.0. engine.mjs handles material textures, projection, depth, culling, panorama reflections and a nearby planar mirror pass. It also supplies Canvas 2D equirectangular projection with bilinear sampling at rest. No external CDNs, tracking or keys. |
| Resilience | preview.py prepares a lower-detail 3D mesh with two approximate lighting states. flight.mjs projects its vertices with perspective, triangle coverage, a depth buffer and shaded colors on Canvas 2D. Use this for capable browsers without WebGL 2. Keep free flight independent of ground constraints. |
| Maps | The portable viewer uses metric SVG slabs, wall segments, door arcs, glazing, stair links and camera numbers. For a photoreal plan, cast vertical rays from about 1.6 m above each finished slab, mask voids, ignore ceilings and upper storeys, apply the same XY transformation to every label and keep the aspect ratio. Do not reuse old pixel offsets. |
| Testing | room checks in model.py, doorcheck.mjs, routes.mjs, smoke.mjs, and optional Mesa EGL with GLES via gpucheck.py. Run the latter from a traced output's studio directory to check two representative frames. Inspect all station frames at both times independently. Exercise real browser interactions when available. |
| Delivery | Use the installed hosting connector, a user-approved static web host, or Python http.server bound to localhost for local work where allowed. Save generated standalone files in the user's approved workspace. Only deploy dist. Keep sources and customer drawings private. |

### Fallback order

Use the supplied full engine when available. Run the basic profile with Python, NumPy, SciPy, Pillow and Node if Embree or a compiler is unavailable. For native renderers outside this stack, preserve the camera and geometry contract. Blender/Cycles can bake equirectangular views and export GLB. Three.js or Babylon.js can consume validated GLB and implement equivalent collision, picking, maps and flight. These are options for other hosts. The bundled engine renders directly with WebGL. Run only tools you can actually call. Do not claim that a named substitute was used.

For video delivery on request, record authorized camera paths from the generated scene, interpolate positions along a collision-safe spline with eased turns, render at fixed frame intervals, then encode silent frames with FFmpeg. Keep the interactive site as a separate output. On limited agents deliver the normalized input and unexecuted commands with a precise capability report.

## Acceptance and delivery

Run all applicable checks on every revision. Save a private matrix with source, expected, measured, result, correction and remaining uncertainty. Count tested stations and actual views. Distinguish untested, simulated, rendered, browser-tested and measured on a device.

### Model checks

- Verify units and vertical datum, closed faces, plausible sill and head heights, stair voids, complete floors, landing headroom and safe boundaries in the visualization. Compare clear wall faces against every independent dimension. Inspect measurements.json. Width and depth need separate comparison even if areas agree. Open edges and missing dimensions require manual review. Review sections and photo matches. Do not use these results as a construction sign-off.
- Inspect every entry, kitchen and bathroom relationship, window, garden portal, balcony, roof door and bedroom assignment. Confirm doors from the approach and reverse side. Keep full leaves on hinge pins. The automated check samples the panel at each degree through 90° against registered plan solids and walks through every opening in both directions. Check handles, trims, height, adjacent simultaneous door states, unregistered details and slider pockets visually. A successful sweep does not prove real hardware clearance.
- Run node routes.mjs in the generated studio. Inspect every disconnected station. Use the same solver as the viewer. Confirm a round trip from the entrance, ascent and descent of every flight, landings in both directions, movement beside furniture, and collision with glass, vehicles, railings and outer walls. Check for gaps a camera can fall through. The search uses a 0.10 m grid and 0.215 m body radius. A narrow path can need finer sampling. Confirm true obstructions before editing architecture.
- For a U or L stair, define a polyline along travel, the run widths and cumulative height at each landing. Project the camera onto its current segment, switch only at a joined endpoint, and interpolate elevation by run distance. Retain the previous segment until a valid transition. Keep landings level, count each riser once, generate a continuous inner rail from the same joins, block shafts, and traverse the exact waypoint list forwards and backwards. Check left and right while facing the lift from the hall. Extend model.py, physics.mjs, map rendering and tests before using this case.

### Experience checks

1. Inspect contact sheets of every day and night frame. Check for blank panels, cut doors, light clipping, opaque glass, mirrors showing the wrong room, floating objects, duplicate surfaces, furniture scale, closed exterior apertures and camera spawns behind walls. Use a wider portrait field of view and avoid extreme edge stretching.
2. Test station jumps, previous, next, auto pause and a clear ending. Commit image, room title and floor together after decode. Toggle time without losing pose. Verify that shared links such as ?view=air and ?view=entry&lang=ar open the requested mode. Test a language change while moving.
3. Check W forward, S back, A left and D right against camera heading at four angles. Test touch drag, on-screen stick, gamepad when available, Shift, reset, fullscreen, reduced resolution, map and HUD visibility. Check mobile portrait, landscape, keyboard focus, tap targets, safe areas and legibility.
4. Select flight from a room and from a direct link. Test height, true vertical top view, manual tilt, orbit cancellation and return indoors. Flight must not snap to the street or use the ground-height solver. Test graphics fallback, network errors and recovery. Check any performance claims on a named device.
5. Run `python "$S/scripts/test.py"` to check the synthetic house and reject obstructed approaches, mismatched dimensions, invalid hinges and collisions during a swing. A passing syntax check alone says nothing about loaded assets.

### Handoff and hosting

Build into clean outputs. Inspect the source model, reports, GLB structure, room count and all URLs. Check for accidental private notes, GPS, credentials and unfinished fixtures in distributable files. Offer offline HTML when suitable and test without a network. Keep the editable source package separate from the hosted dist folder.

For a requested ChatGPT Sites edit, use the current installation's Sites instructions and tools. Resolve the project with get_site, read access_mode explicitly, and preserve the audience. An owner listed alone does not establish privacy. Use get_capabilities and the approved source workflow with a fresh credential, passing secret material only via the supported secure channel. Preview through the supported browser when possible. If an upload exceeds a provider's per-push allowance, use supported staged source uploads, verify the fully assembled tree against the tested build and publish only the complete version. Keep site identity and existing bindings. For owner-only access use save_version_and_deploy_private where supported. For other audiences use save_site_version then deploy_site_version. Resume any existing deployment and poll get_deployment_status only while pending. Verify the final URL and a deep link. Never use a previous project's address for a different property.

On other hosts use an authorized equivalent for static serving with correct JavaScript module, WebP, JPEG, JSON and binary MIME types. Confirm the host does not rewrite mesh URLs to HTML. Return the exact verified URL or explain what remains local.


## Private builds

Keep drawings and output outside version control. Use a clean environment and run `python -m pip install --require-hashes -r requirements.txt` from the skill root. With the portable tool, run init first and use the extracted requirements.txt. Review every published file separately. A scene can reveal the full floor plan even without source drawings.
