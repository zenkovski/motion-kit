# motion-kit

[![tests](https://github.com/zenkovski/motion-kit/actions/workflows/tests.yml/badge.svg)](https://github.com/zenkovski/motion-kit/actions/workflows/tests.yml)

> **This is an older version.** It still works, but I have moved on from it. A better one will replace it here.

Make motion-design films as code. A web page draws each frame, a Python script composes the sound, and ffmpeg joins them. There is no timeline to click and no video generator. The kit is written so that an AI agent can use it on a plain Linux server without a graphics card.

[![An eight-second film: a ball bounces, turns into a square and opens the title motion-kit](docs/intro.webp)](https://github.com/zenkovski/motion-kit/raw/main/docs/intro.mp4)

*Made with this kit, about 100 lines of code: [`examples/intro`](examples/intro). The picture has no sound here, so [download the video](https://github.com/zenkovski/motion-kit/raw/main/docs/intro.mp4) to hear it.*

## The idea
**Every frame is a function of time.** The page has one function, `renderAt(t)`. Ask for second 4.2 and you get the same picture every time. So you can check one moment without rendering the whole film, and several browsers can render parts of it side by side.

**Picture and sound share one list of times.** Both read `cues.json`. Move a hit there and the sound moves with it.

```json
{ "t": { "bounce1": 0.9, "move1": 3.5, "wipe": 5.6 } }
```

**The kit checks its own work.** Every text reports where it lands on the screen. If a text leaves the frame, the render stops before it wastes time.

## Try it
You need Debian or Ubuntu with Node.js 20 or newer.

```bash
bash setup.sh                            # once: tools, headless Chrome, sound library, a short test
bash tools/render_all.sh examples/intro  # sound, key frames, checks, video
```
The film is then in `examples/intro/out/video.mp4`.

## Make your own film
```bash
. tools/env.sh
bash tools/new_film.sh my-film           # makes films/my-film
bash tools/render_all.sh films/my-film   # after you write cues.json, index.html and audio.py
```
Start from a copy of `examples/intro`. To let an AI agent do it, send it this:
```
Read MOTION.md in this repo first, then examples/intro.
Make a 10-second film about <your topic>. Show me the key frames before you render the video.
```

## What is inside
| Path | What it is |
|---|---|
| [`MOTION.md`](MOTION.md) | the craft manual: rules, styles, timing, sound, self-review |
| `examples/intro/` | the film above |
| `harness/render.mjs` | draws frames in headless Chrome and makes the video |
| `lib/mg.js` | easing, springs, squash, text with a position check |
| `tools/` | new film, full render, contact sheet of key frames, font check |
| `fonts/` | fonts with full Czech letters |

## Limits
- It draws with a 2D canvas. Heavy 3D and WebGL effects are slow without a graphics card.
- The checks find text outside the frame. They do not tell you if the film is good. Look at the key frames.
- `setup.sh` is for Debian and Ubuntu. The renderer also runs on Windows, but you install the tools yourself.

## Credits
The renderer and the `mgaudio` sound library come from [mg-styles-15](https://github.com/Vincentwei1021/mg-styles-15) (MIT, see `LICENSE-mg-styles-15`). I patched the renderer for Windows and for Linux without a graphics card, and added the text check. The fonts are from Google Fonts (OFL and Apache).
My part is the drawing helpers, the tools, the manual and the example.
