# Video Production | Audio, Slides, and Timing

**Research notes and design decisions · 10 December 2026**  
**Status:** Creator Studio creates the brief, timestamped outline, draft narration, and separate worksheet and answer key. The app does not yet generate audio, render MP4 files, or upload to YouTube.

## What vidIQ documents

[Official vidIQ documentation](https://vidiq.com/agent-skills/) lists separate tools for voiceovers (`vidiq_voiceover_generate`), clips from prompts (`vidiq_generate_video`), and combining images or clips with narration, music, and text (`vidiq_compose`). Narration can be prepared by line or scene. Composition takes scene durations and combines media. Check the video and audio lengths so the final sentence is not cut off.

**Not verified:** vidIQ's text-to-speech engine, internal rendering library, and alignment algorithm. A tool name or product recommendation in a blog does not show that vidIQ uses ElevenLabs, FFmpeg, or any other library internally.

## Production decisions for Physics Ecosystem

**Use the audio as the timing reference.** Start with one learning goal from a syllabus section. Use the book for explanations and examples, check scope against the [syllabus map](SYLLABUS-MAP.md), and time the visuals to the narration. For 5–15 minute physics lessons, prefer accurate diagrams and local renders you can review. Use generative clips only for a specific visual need, not as a substitute for a diagram that must be precise.

| Stage | Starting point | Output |
| --- | --- | --- |
| Brief and script | Creator Studio (Rust), with a teacher checking the physics | One goal, a scene-by-scene script, an exercise, and a storyboard |
| Narration | The owner's recording or an approved voice model | One audio file per scene. Do not create a new voice clone or incur costs without approval. |
| Timing | [ffprobe](https://ffmpeg.org/ffprobe.html) for file duration; optional [forced alignment](https://elevenlabs.io/docs/overview/capabilities/forced-alignment) for word-level timing | Start and end times, pauses, visual cues, and SRT/VTT subtitles. Scene audio duration does not provide word timestamps. |
| Visuals | SVG/Canvas with local assets; real photos or demonstrations where useful | Original diagrams, labels, equations, arrows, graphs, and animations aligned to cues |
| Assembly and QA | [FFmpeg](https://ffmpeg.org/documentation.html) for rendering and mixing; ffprobe for verification | A preview MP4, separate subtitles, and final duration. Lower the music under narration and preserve practice pauses. |
| Publishing | Physics Ecosystem only, with approval of the final version | Check the approved video, title, description, channel, and visibility before sending. Verify the URL after publication. |

## From the learning goal to a script and exercise

Use the [Creator Studio workflow](CREATOR-AGENTS.md#draft-narration-and-worksheets-from-the-syllabus) to select the syllabus, Bloom process, and task verb. Choose an original example that matches the Learning Goal, then prepare the supporting visuals and one exercise. At final review, check that both the example and the exercise address the same goal and that the answer is not revealed before the thinking pause. Download the student worksheet and teacher key separately. Measure the recorded narration; the text draft alone does not prove the video will fit the target duration.

## Timing and visual style

1. **Opening:** Start with a question or a real phenomenon. For the 10-minute preset, aim for about 30 seconds.
2. **Main section:** Explain the concept, work through an example, address a misconception, and give one question in a new context. Use natural transitions and pauses. Give viewers time to think before showing the answer.
3. **Closing:** Summarise when the idea applies and direct viewers to the chapter and follow-up practice. Presets: **5 minutes** for a short lesson, **10 minutes** for a concept in depth (default), and **15 minutes** for practical work, graphs, or multi-step problems. See the [Creator Studio notes](CREATOR-AGENTS.md#video-duration-presets) for the research behind these choices.

Use [Cognito's energy lesson](https://www.youtube.com/watch?v=JGwcDCeYRYo) as a visual reference and the [PLA Academy 9702 video](https://www.youtube.com/watch?v=Q7twwJbocDM) to compare scope. Do not copy their scripts, visuals, audio, or scene order. In our own example, when the narration says *“energy transfers to the surroundings”*, an arrow moves from the object to its surroundings and the label appears at the same moment. Use motion to explain a change, not to decorate the screen.

**First preview:** Make one 30–60 second physics scene. Check the concept and units, sync between narration and labels or movement, phone readability, and clear audio. Use what you learn before rendering a full lesson. A preview is not approval to publish.

## Cognito: production tools and timing

The [Cognito Digital Artist/Animator job description, May 2025](https://startup.jobs/digital-artist-animator-for-cognitos-educational-videos-cognito-education-6746275) names **Adobe Illustrator** for diagrams and artwork, **Adobe After Effects** for layout and animation, and **iMovie or Final Cut Pro** for pairing the rendered animation with audio. It describes a handoff in which the animator receives the script and narration. This is evidence of the workflow advertised for that role, not a production log for every video. The microphone, voice-processing tools, plugins, and exact setup for the linked energy lesson are not verified.

For Physics Ecosystem, adopt the timing technique rather than the software subscriptions: mark the spoken cue, change just the relevant object, then hold the result long enough to read. Put answer reveals after a deliberate pause. Keep an audio-first timeline with scene ID, cue time, visual action, and answer-reveal time. Use one high-contrast accent in teaching mode, with line style, symbols or labels as a second cue so meaning never depends on colour alone.

## Scientific line drawings and technical schematics

The supplied archives were sampled visually, not audited page by page. Page numbers in parentheses are PDF positions, not necessarily the printed page numbers. The 0625 sample is one question paper selected from the supplied folder.

| Sample reviewed | Visual technique to adopt |
| --- | --- |
| 9702/11 May/June 2020, PDF p. 8 | Velocity–time graph with a fine grid; projectile diagram uses directional arrows, a horizontal reference and dimension labels. |
| 9702/21 May/June 2020, PDF p. 12, Fig. 4.1 | Optics schematic: isolate the light path, double slit and screen; mark distances and note when an illustration is not to scale. |
| 9702/31 May/June 2020, PDF p. 11, Figs. 2.2–2.3 | Apparatus: differentiate stand, clamp and bench, label the measurement endpoints, and use a second drawing to show the changed angle. |
| 9702/41 May/June 2020, PDF p. 6, Fig. 1.1 | Model motion with a sequence of small diagrams, consistent geometry and explicit time labels. |
| 9702/51 May/June 2020, PDF p. 4, Fig. 1.1 | Use a separate detail view for a quantity too small to read on the apparatus diagram. Keep the planning prompt separate from any worked solution. |
| 0625/61 May/June 2020, PDF pp. 3, 5 | Use standard circuit symbols, enlarged meter scales for reading, and a separate graph with an explicit scale and variable labels. |
| 0893/01 April 2024, PDF p. 62, Q11(b) | Use a simple labelled box and arrows to show inputs and outputs before introducing more abstract models. |

PDF inspection found vector paths in the sampled diagram regions. The sampled 0625 PDF reports Adobe InDesign CC 2015 in its metadata, evidence of the document's layout/export workflow only. The PDF contents do not establish which program drew the original figures. The visual method is **scientific line drawing / technical schematic illustration**, not a single software package.

### Our baseline: one original drawing, two outputs

- **Source:** editable SVG with separately named geometry, labels, data and cue layers. Author manually in [Inkscape](https://inkscape.org/) or generate consistently from templates. Use real photos only to orient students where a physical detail matters.
- **Book / practice:** monochrome SVG or vector PDF; use clearly separated strokes, arrowheads, units, labels and a white background. Use standard circuit symbols; specify when a schematic is not to scale. For quantitative graphs, use labelled axes with units, explicit scales, crosses for measured data and a separate best-fit line (not dot-to-dot). Discuss an anomalous point before excluding it; do not silently hide it.
- **Video:** use the same geometry, progressively reveal labels and motions from the approved narration. Start with our existing SVG/Canvas plan and FFmpeg. [Manim Community](https://docs.manim.community/en/stable/examples.html) is optional for equation transitions, time-dependent plots or spatial views; 3D should clarify geometry, not replace a readable 2D measurement view.
- **Depth progression:** Basic: identify the apparatus or read one quantity. Intermediate: make a measurement, calculate or interpret the graph. Advanced: justify controls, evaluate uncertainty, or design and defend a test. Use the syllabus and [learning-depth map](LEARNING-DEPTH.md) to choose the expected evidence. Original pilot example: identify the pendulum's length from pivot to bob centre, time ten swings, then compare the reliability of one-swing and repeated measurements.
- **Review before publication:** check the science, meeting points of leader lines, units and scale, graph integrity, pause before the answer, and legibility on a phone and in grayscale print. Use [Cambridge's copyright guidance](https://help.cambridgeinternational.org/hc/en-gb/articles/115004418469-How-do-I-apply-for-permission-to-use-Cambridge-copyrighted-material): supplied papers are internal style references. Publish our own diagrams, questions and data, not scans, traces, question text or mark schemes. Do not add private Drive links to the public repo.
