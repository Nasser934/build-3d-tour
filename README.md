<div align="center">

**English**　·　[العربية](README.ar.md)

# Build 3D Tour

**Walk through a floor plan before the first wall goes up.**

[Download the skill](https://github.com/Nasser934/build-3d-tour/raw/refs/heads/main/docs/build-3d-tour.zip)　·　[Download tour ZIP](https://github.com/Nasser934/build-3d-tour/raw/refs/heads/main/docs/Courtyard-House.zip)　·　[Installation](#install)　·　[Run locally](#local-build)

<img src="docs/cover.jpg" width="100%" alt="A mint wireframe becomes a warmly lit courtyard villa with an exposed staircase and olive tree">

<sub>Concept artwork created with ChatGPT Images. The walkthrough and stills below use the actual demo model.</sub>

</div>

Build 3D Tour pairs an **AI skill** that reads architectural drawings with a **local renderer** that turns a reviewed metric model into a browser walkthrough. Follow the stairs, fly over the roof, inspect door clearances and switch between English and Arabic without leaving the room.

## Take the tour

<a href="https://github.com/Nasser934/build-3d-tour/raw/refs/heads/main/docs/Courtyard-House.zip"><img src="docs/preview.webp" width="100%" alt="Walk through the entrance, cross the lounge, climb the stairs and reach the terrace"></a>

[Download offline ZIP](https://github.com/Nasser934/build-3d-tour/raw/refs/heads/main/docs/Courtyard-House.zip)　·　[MP4 video](https://github.com/Nasser934/build-3d-tour/raw/refs/heads/main/docs/walk.mp4)

**Two levels, five viewpoints, day and evening.** To explore offline, download the 6.6 MB ZIP, extract it and open `tour.html` in a modern browser with JavaScript enabled. If your file manager shows a blank preview, open the file in a browser. The download starts in Arabic. Select English in the top menu.

| Daylight | Stair hall | Evening light |
|:---:|:---:|:---:|
| [![Sunlit lounge](docs/day.jpg)](docs/day.jpg) | [![Stairs and handrail](docs/stairs.jpg)](docs/stairs.jpg) | [![Same lounge after sunset](docs/night.jpg)](docs/night.jpg) |

Try the **Lounge** on the map. Press **N** to compare the lighting at the same viewpoint. Switch to **Walk**, move through the hall, then press **T** to look straight down and keep moving.

![Animated diagrams showing a route through a plan, a hinged door sweep and separated storeys](docs/flow.svg)

| Action | Keyboard | Touch or mouse |
|---|---|---|
| Look and move | WASD · Shift to speed up | Drag to look · use the stick to move |
| Fly above the building | T · E to rise · Q to descend | Top · Rise · Lower |
| Inspect the plan | M | Map → Door swings |
| Restore the view | R · H toggles controls | Center |

## Install

**[Skill ZIP](https://github.com/Nasser934/build-3d-tour/raw/refs/heads/main/docs/build-3d-tour.zip)** contains the skill folder, engine, tests and dependencies list. Review [the instructions](SKILL.md) and [scripts](scripts) before installing. The demo and large examples stay separate.

### Claude and ChatGPT

- **[Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude)** — Enable code execution and file creation. Open **Plugins → Add → Upload plugin** and select the ZIP. If you see **Customize**, use **Skills → + → Create skill → Upload a skill**. Enable the skill.
- **[ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)** — Where Skills is available, choose **Plugins → Skills → Add → Upload from your computer**. Review the scan result, then type `@` to select the skill.

### Claude Code, Codex, Gemini CLI and GitHub Copilot

Extract the ZIP **once** into the parent directory below. The resulting path must end in `build-3d-tour/SKILL.md`. Choose one location. The last three tools can share the same personal directory.

| Tool and official guide | Personal directory | Project directory | Use it |
|---|---|---|---|
| [Claude Code](https://code.claude.com/docs/en/skills) | `~/.claude/skills/` | `.claude/skills/` | `/build-3d-tour` |
| [Codex CLI & IDE](https://developers.openai.com/codex/skills/) | `~/.agents/skills/` | `.agents/skills/` | `/skills` or `$build-3d-tour` |
| [Gemini CLI](https://geminicli.com/docs/cli/skills/) | `~/.agents/skills/` | `.gemini/skills/` | Check `/skills list`, then describe the task |
| [GitHub Copilot](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills) | `~/.agents/skills/` | `.github/skills/` | Ask a skills-enabled agent to use Build 3D Tour |

On macOS or Linux, run **one** of these commands from the download folder.

```sh
# Claude Code
unzip -n build-3d-tour.zip -d "$HOME/.claude/skills"

# Codex, Gemini CLI or Copilot
unzip -n build-3d-tour.zip -d "$HOME/.agents/skills"
```

Start a fresh session if the skill is missing. Installation gives the agent instructions and source code. Rendering also needs [the runtime](#local-build). Hosted assistants may restrict native tools. If your assistant can only prepare the model, download its `project.json` and build locally.

**Other assistants** — Attach [PlanTour.md](portable/PlanTour.md) and [PlanTour.py](portable/PlanTour.py) with your drawings. The assistant needs file access and code execution to render.

## Your first project

Attach plans, sections and any photos that clarify openings. Include a known length if the drawing has no usable scale.

> Use Build 3D Tour on the attached plans. Start in English with Arabic available. Compare the room dimensions with the drawings, check every door swing and walk the stairs in both directions. Mark assumptions. Deliver a local preview and editable model.

```text
Tour: en | Report: ar | Quality: draft | Publish: none
```

The survey collects PDF pages and words, DXF entities and photo metadata. **The agent interprets this evidence** and writes [the model](references/model.md). Compare the [office drawing](examples/office/office.pdf) with [its JSON](examples/office/project.json). The drawn gap scales to 1.10 m, but its annotation specifies 1.00 m. The model uses the written width and records how the location was estimated.

## Local build

Keep private inputs outside the checkout. [Security and dependency policy](SECURITY.md) · [Download the dependency lock](requirements.txt)

Use **Python 3.11+**, **Node.js 20+** and Git. The following commands use a POSIX shell and the full repository, which includes both examples.

```sh
git clone https://github.com/Nasser934/build-3d-tour.git
cd build-3d-tour
python3 -m venv .venv
. .venv/bin/activate
python -m pip install --require-hashes -r requirements.txt
python scripts/test.py
python scripts/survey.py office-evidence examples/office/office.pdf
python scripts/build.py examples/office/project.json office-preview --quality basic --offline
```

Open `office-preview/tour.html`. Use a fresh output directory each time. On Windows, activate the environment with `.venv\Scripts\Activate.ps1` in PowerShell.

| Profile | Result | Native ray tracer |
|---|---|---|
| `check` | Geometry, dimension, door and route checks | No |
| `basic` | Walk, fly, maps, approximate lighting and GLB | No |
| `draft` | Adds 1024 × 512 panoramas for review | Yes |
| `final` | 4096 × 2048 panoramas for each lighting state | Yes |

For traced builds use Linux with **g++**, **OpenMP** and **Embree 4** providing `libembree4.so.4`. These are system dependencies. The downloadable tour uses the draft profile. To reproduce the house at full resolution, run the following from the repository root.

```sh
python scripts/build.py assets/example.json house-final --quality final --language en --offline
```

**Delivery** · Open `tour.html` offline, share `scene.glb` for mesh exchange or serve only `dist/` on a static host. Keep the editable JSON, source drawings and measurement report private. The viewer uses WebGL 2 with a lighter Canvas fallback.

## What the checks mean

The door test samples hinged leaves at one-degree intervals against registered obstacles and checks passage from each side. The viewer shows fixed open leaves. The animation above illustrates the test. A route check verifies that stations are reachable in the model. Neither test certifies construction clearances.

The starter engine handles axis-aligned walls, rectangular floor patches and straight stairs. Curved walls, sloping surfaces and stairs with turns require extensions. Dimensions depend on source quality. Verify critical measurements on site.

[Drawing review](references/evidence.md) · [Model schema](references/model.md) · [Languages](references/languages.md) · [Toolchain](references/toolchain.md) · [Verification](references/verification.md)

---

[MIT License](LICENSE)　·　[العربية](README.ar.md)　·　[Back to top](#build-3d-tour)
