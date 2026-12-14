# Physics Ecosystem: Creator Studio

Physics Ecosystem helps teachers turn a syllabus topic into a lesson plan for YouTube: a learning goal, a draft title and thumbnail brief, a narration outline, and matching student practice. This repository contains two starting points: a hands-on video tutorial and a separate local planning app.

## Start here

| If you want to… | Open |
| --- | --- |
| **Make your first teaching video** | [YouTube Production Starter](youtube-production/README.md#windows-quick-start-same-as-the-beginner-pdf). Render an eight-second Full HD speed–time graph on Windows, then try the worksheet or add your own voiceover. The tutorial also includes adaptations for Mathematics, Biology, and Chemistry. |
| **Plan a physics lesson in the app** | [Run Creator Studio locally](#run-creator-studio-locally). Choose a syllabus section and create an editable draft. |
| **Review the full production workflow** | [Production Playbook and Lesson Catalog](docs/PRODUCTION-PLAYBOOK.md) (Indonesian), including example lessons, video presets, narration, worksheets, and quality checks. |
| **Find visual assets** | [Subscribe and Bell Brand Kit](brand-kit/subscribe/README.md), with curriculum palettes, icons, and transparent overlays for Physics, Math, and PlayLab. |

**Project status:** Creator Studio is a local, rule-based prototype. It does not use LLM agents to create drafts, fetch real YouTube analytics, render video, or publish to YouTube. The tutorial renders video separately using Manim. Physics Ecosystem is independent of ScanGrade and ScanMeet and is not affiliated with vidIQ.

## Plan a lesson

1. **Choose a syllabus section.** The [syllabus references](docs/SYLLABUS-REFERENCES.md) and [topic and section map](docs/SYLLABUS-MAP.md) cover Cambridge, the Indonesian national curriculum, IB, CSCA, and OSN 2026. The dashboard shows syllabus, topic, and section. Progress checklists stay in the same browser.
2. **Set the learning goal.** Choose the language, learning depth, Bloom’s cognitive process, and a command word. If you leave **Learning Goal** blank, the app fills it in when it creates the draft. See [syllabus autocomplete](docs/SYLLABUS-AUTOCOMPLETE.md) and the [learning depth guide](docs/LEARNING-DEPTH.md). The guide is a teaching aid, not an official cross-curriculum glossary.
3. **Review the script and practice.** The opening, main section, and closing are draft scripts, not recordings. Student worksheets and teacher keys download as separate Markdown files with syllabus references. Some sections have original questions with worked solutions; others provide guided questions and answer criteria that still need a lesson-specific example.
4. **Check that everything teaches the same goal.** Use **Lesson alignment and quality review** to match the narration, visuals, and worksheet. Work through one worksheet question in the video, with time for students to think before revealing the answer. Use the other two for follow-up practice. Before release, check the audience, concept accuracy, depth, audio, slide and subtitle timing, and whether students can apply the concept to a new question.

When planning practical work, distinguish hands-on exams, written planning and analysis, and enrichment. The CSCA and TKA experiment examples are enrichment, not official practical exam components.

### Manage and back up drafts

Create, open, edit, or delete drafts. The app keeps one draft per combination of settings. Syllabus badges reflect saved drafts and are separate from the browser’s progress checklist. Older drafts can be refreshed with **Edit → Save changes**.

In **Saved Plans**, use **Export JSON** for a backup you can reimport or **Export Markdown** for a readable copy. **Import JSON** validates the backup and opens it in the form; it does not save until you choose **Save imported draft**. Imports include the brief, script edits, questions, and answers, but not IDs, publication status, or browser checklist flags. If the draft already exists, choose **Open existing draft** instead. Keep JSON backups private: they can contain answer keys.

## Run Creator Studio locally

You need Rust (see `rust-toolchain.toml`) and a C compiler for native dependencies. The repository includes compiled CSS, so the dashboard does not rely on a CDN. You only need Node.js 24 and npm if you rebuild the CSS.

From the repository root:

```bash
cargo run --locked
```

Open [http://127.0.0.1:8080](http://127.0.0.1:8080). For a first test, select **Besaran Fisika dan Satuan** (Physical Quantities and Units), choose Indonesian, and select a duration and an opening approach. The default is 10 minutes; 5 and 15 minutes are also available. Choose a related chapter and add an audience and learning goal if needed. Review the generated draft before downloading it.

The default mode keeps up to 100 drafts in memory. To keep drafts after restarting, set `CREATOR_LOCAL_DRAFTS` to an absolute JSON file path in a private, writable folder. Run only one app instance per file. This option is ignored when `DATABASE_URL` is set.

**Keep the demo on localhost.** It has no sign-in or role-based access control. Do not expose it to the internet.

### Rebuild the frontend and run checks

```bash
npm ci --ignore-scripts
npm run css:build
cargo fmt --check
cargo test --locked
```

### Optional PostgreSQL storage

Use an empty database dedicated to Physics Ecosystem. Set `DATABASE_URL` in your local environment only. If the connection or migrations fail, startup stops rather than falling back to memory. Do not reuse a ScanGrade, ScanMeet, or production database. For a remote database, connect over an encrypted private connection and keep the app bound to localhost.

```bash
# Example: dedicated local database with development authentication configured.
DATABASE_URL=postgresql://localhost/physics_ecosystem cargo run --locked

# Run only against an empty, disposable test database.
TEST_DATABASE_URL=postgresql://localhost/physics_ecosystem_test cargo test --locked postgres_crud -- --ignored
```

### Optional vidIQ connection check

**Local (default)** mode does not contact vidIQ. If you have an MCP API key, **vidIQ → Check connection and credits** checks your connection and balance without using credits. Draft generation remains local. The adapter does not upload or publish videos or call paid services.

Follow [vidIQ’s MCP setup guide](https://support.vidiq.com/en/articles/15082430-vidiq-mcp) to create or revoke an API key. It is separate from your credit balance and any ChatGPT OAuth token. Run the following once in the shell of the user running Creator Studio (inside WSL if you run Studio there). The key is entered at a hidden prompt.

```bash
(
  set -eu
  umask 077
  dir="$HOME/.config/physics-ecosystem"
  mkdir -p "$dir"
  chmod 700 "$dir"
  tmp="$(mktemp "$dir/.vidiq.XXXXXX")"
  trap 'rm -f -- "$tmp"' EXIT
  read -rsp 'vidIQ MCP API key: ' key </dev/tty
  printf '\n'
  test -n "$key"
  printf '%s\n' "$key" > "$tmp"
  unset key
  mv -f -- "$tmp" "$dir/vidiq.key"
)
```

Creator Studio reads the private file when you click the check button, so no restart is needed. The key is not stored in the repository, draft JSON, or browser. To disconnect locally, remove `~/.config/physics-ecosystem/vidiq.key`. To invalidate the key, revoke it in vidIQ.

## Local API

| Endpoint | What it does |
| --- | --- |
| `GET /health` | Checks that the app is running; does not check dependencies. |
| `GET /api/learning-depth` | Lists the three learning depth levels for each syllabus. |
| `GET /api/syllabi` | Lists syllabus topics and sections, including TKA Physics and CSCA Physics. |
| `GET /api/catalog` | Returns a sample chapter with English and Indonesian videos and channel destinations. It does not grant publishing access. |
| `POST /api/plans` | Creates a draft. See the sample request below. |
| `POST /api/plans/import-preview` | Validates and previews a version 1 JSON backup without saving it. |
| `GET /api/plans` | Lists the 100 most recent drafts. |
| `GET /api/plans/{id}` | Reads a draft. |
| `PUT /api/plans/{id}` | Regenerates a draft using the same request shape as create. |
| `DELETE /api/plans/{id}` | Deletes a draft. |
| `POST /api/vidiq/balance` | Checks the optional vidIQ credit balance from localhost. Requires the `X-Creator-vidIQ: balance` header. |

```json
{"topic":"Besaran Fisika dan Satuan","language":"id"}
```

Use `id` for Indonesian or `en` for English. The optional `brief` can include `duration_seconds` (300, 600, or 900), `angle` (`prediction`, `demonstration`, or `misconception`), `audience`, `objective`, `depth` (`basic`, `intermediate`, or `advanced`), and references such as `chapter_id` or `syllabus_section_id`. Existing drafts and requests without a `brief` are still supported.

See the [Creator Studio integration roadmap](docs/CREATOR-AGENTS.md) for planned work. No Google, vidIQ, or AI service keys are required to try the local app.
