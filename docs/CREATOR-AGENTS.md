# Creator Studio modules and development roadmap

## What works today

| Stage | Output | Current limits |
| --- | --- | --- |
| Ideas | Three angles for one topic | Rule-based suggestions, not estimates of demand |
| Packaging | Title options, thumbnail direction, and description | No data-backed CTR score or recommendation is claimed |
| Outline | Timestamped opening, main section, and closing (5/10/15 minutes), shot list, and practice pauses | Timings are targets until narration is recorded |
| Narration and worksheet | Learning Goal, editable narration, and separate worksheet and answer key | Rule-based drafts still need teacher review |
| Quality assurance | Checks for factual accuracy, asset rights, accessibility, and approvals | Human review is still required |

Workflow: **brief → ideas → packaging → outline → production notes → human review**. The opening determines the angle, title, thumbnail, and first scene. The duration sets the timeline, including practice pauses. Each plan keeps its outputs and stages in one draft that can be edited or exported as Markdown. The app prepares text and production notes; it does not generate audio or other media, or upload content. The UI and API share the same data. English and Indonesian drafts do not require an external service.

See [Video Production Notes](VIDEO-PRODUCTION.md) for findings about vidIQ, syncing audio with animation, and the local rendering plan.

<a id="draf-narasi-dan-worksheet-dari-silabus"></a>
## Draft narration and worksheets from the syllabus

1. In [local Creator Studio](http://127.0.0.1:18081/), choose **Syllabus → Topic → Section → Use for a plan**. Select the draft language, depth, Bloom cognitive process, and task verb. A verb on its own does not determine the Bloom level. The task and the evidence learners must produce determine its depth. See the [syllabus map](SYLLABUS-MAP.md) and [learning-depth guide](LEARNING-DEPTH.md).
2. Enter a **Learning Goal** if you want a more measurable objective. If left blank, Creator Studio drafts one from your topic and verb. **Generate narration draft** creates the opening, main section, and closing. Complete the notes in brackets, examples, and answer reasoning before recording.
3. Create, open, edit, or delete drafts in **Saved plans**. There is only one draft per combination of syllabus section, depth, Bloom process, task verb, and language. Without a syllabus, the topic name replaces the section. The draft indicator reflects what is saved, not learning progress. Use **Open existing draft** to continue. You can recreate a deleted combination. Existing drafts still open; **Edit → Save changes** adds the new structure without making a copy.
4. Open **Worksheet** and **Separate answer key** to download two Markdown files. Check the student file before sharing it; the answer key is not included with the questions. The prepared AS 9702 measurement and IB kinematics examples use original data and full solutions. For other sections, complete the guided practice examples; the key provides open-ended marking criteria.
5. A link to the **official source** appears when you select a syllabus section. The [syllabus map](SYLLABUS-MAP.md) and [learning-depth guide](LEARNING-DEPTH.md) are also available from the brief, draft, and downloads. Check that the objective, narration, visuals, questions, and answer key assess the same skill. Follow the [production guide](VIDEO-PRODUCTION.md) before making audio or video.

## Next steps, in priority order

1. **Read-only channel research.** Add official [YouTube Data API](https://developers.google.com/youtube/v3) and [YouTube Analytics API](https://developers.google.com/youtube/analytics) adapters. Keep public statistics separate from your own channel statistics, which require OAuth and owner consent. Record the source, retrieval time, and date range. Compare new videos at the same age after publication instead of ranking raw counts. Define quota handling, timeouts, exponential backoff, caching, and job cancellation.
2. **Workspaces and access.** Scope each query to the correct workspace or tenant. Enforce owner, editor, reviewer, and viewer roles in the backend. Add authentication, server sessions, CSRF protection for changes, audit records, access revocation, retention, and tests confirming that access across workspaces is denied. Keep secrets in a secret store. Do not use production accounts or shared databases in the demo.
3. **Scripting, visuals, and QA agents.** Use one repeatable worker per task, with versioned and validated inputs and outputs. Give model adapters a fixture mode, cost and time limits, cancellation, bounded retries, and review of physics facts and exercises. Treat research and model inputs as untrusted data. Use FFmpeg for local rendering and subtitles. Use recordings and assets only with the owner's permission. Initial drafts use local rules; full script and audio generation are not yet available.
4. **Review, then publish.** Save the exact final video, title, description, visibility, channel, and time for owner approval. For future publishing, use OAuth with the appropriate scope, an idempotency key, status reconciliation, and an audit record. Keep publishing credentials separate from read-only credentials. If a connection drops, check the result of the first upload before retrying.

**P0:** Produce a complete draft for one physics topic, ready to review in the dashboard, without runtime network access. **P1:** Show the owner official channel data rather than fixture data. An owner-controlled OAuth project is needed for a live P1 test. VPS or public deployment, AI agents, and YouTube uploads have not been enabled.

## Physics books and YouTube

Use the book as the main source. A chapter can have English and Indonesian videos or different lesson types, such as a concept lesson, demonstration, or practice session. Reuse a suitable video if it is already public. The initial catalogue links the **AS Level 9702 Topic 01** summary with two published videos. Selecting a chapter adds a link back to the reading in the draft description. The app does not yet read chapter contents automatically, edit book pages, or generate QR codes.

The app has one target channel: [Physics Ecosystem](https://studio.youtube.com/channel/UCwWKL24pCVZB0EgMgQkN8vA) (`UCwWKL24pCVZB0EgMgQkN8vA`). This ID is not a credential. The status is **target only**: Creator Studio itself has not been granted OAuth access. A connection used for earlier publishing does not give this app a token. When implementing uploads, check that the OAuth channel matches this ID, never send drafts automatically, and record the URL after YouTube confirms visibility. After approval, the queue may upload and publish **that exact approved version** without another click. For a custom integration, see [videos.insert](https://developers.google.com/youtube/v3/docs/videos/insert), including visibility limits for unaudited API projects.

See the [Learning Depth Guide](LEARNING-DEPTH.md) for task verbs, core concepts, practical work, and evidence of understanding at each level.

<a id="preset-durasi-video"></a>
## Video duration presets

- **5 minutes:** introduce or review one idea.
- **10 minutes (default):** one learning goal, one worked example, and one transfer question that asks learners to explain their reasoning. Opening: 0:00–0:30. Main section: through 9:15. Closing: through 10:00.
- **15 minutes:** practical work, graph interpretation, or a multi-step problem.

These are design choices, not research-based duration limits. Research on [MOOC video length and engagement](https://juhokim.com/files/LAS2014-Engagement.pdf), [segmentation](https://maria-wirzberger.de/wp-content/uploads/2019/01/Rey2019_Article_AMeta-analysisOfTheSegmentingE.pdf), and [quizzes during lectures](https://pmc.ncbi.nlm.nih.gov/articles/PMC3631699/) supports breaking lessons into sections and checking understanding. Watch time does not prove learning; ask a question in a new context.
