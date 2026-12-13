# Brand kit: Subscribe + Bell

Reusable, silent 4-second YouTube overlays for **Physics Ecosystem**, **Math Ecosystem**, and **PlayLab Ecosystem**. The [palette manifest](curricula.json) includes 12 Physics, 8 Math, and 1 shared PlayLab preset. Every variant has a written curriculum label; colour is not the only cue.

![Examples of the Physics, Math and PlayLab overlays](preview/variants.jpg)

## Ready to use

- **[Download all 21 transparent WebM overlays](overlays-webm.zip)**. Use these if the editor supports VP9 with an alpha channel.
- To generate edit-friendly **QuickTime MOV (QTRLE + alpha)** instead, install Python 3, Pillow 10.1+, FFmpeg, and the Montserrat/Inter font families, then run `python render_subscribe.py`. The script reads the three companion icons and `curricula.json`, writes to its own folder, and does not publish or access an external service. Add `--starter` for five sample presets. If a system font is not detected, set the optional `CTA_FONT_DIR` environment variable to the folder with the font files.
- Import the overlay as a layer above the episode. Place it after a useful explanation or near the outro, usually once per video. Leave captions, axes, equations, and vertical platform controls unobstructed.

## Visual rules

| Brand | Base | Anchor accents | Tagline |
| --- | --- | --- | --- |
| Physics | `#061A2D` | cyan `#26DDF1`, amber `#FFAC40` | Predict. Test. Explain. |
| Math | `#2C123B` | coral `#FF806D`, apricot `#FFC78A` | Understand first. Solve with confidence. |
| PlayLab | `#151252` | mint `#72F3A5`, amber `#FFBD54` | One theme across Roblox Studio tutorials. |

Use the curriculum accent gradient on the outline, title card, thumbnail or worksheet header, not to recolour the meaning of a variable. Use **Montserrat** for titles and **Inter** for body text and captions. Use a mathematical typeface or TeX for equations. Keep graphs and calculations 2D when that makes them clearer. Test the crop, contrast and captions on a narrow screen.

The animated icon is not a button. For a clickable CTA, add YouTube's native **Subscribe** end-screen element where available. Viewers control their own notification bell. Nobody is subscribed and no notifications are enabled by this template.

No recordings, models, credentials, student records, answer keys or private production links are included.
