# Getting started

Everything is in one file, [`index.html`](../index.html). There is nothing to install and nothing to build.

## Run it

```bash
python -m http.server 8000
```

Open <http://localhost:8000>, edit `index.html`, and refresh. Opening the file directly works too.

## Where things are

The script reads from top to bottom, and a comment marks each part.

| Section | What it holds |
| --- | --- |
| Icons | `ICON`, the eleven line icons |
| Five palettes | `SKY`, every colour and light direction, one entry per hour and one for the storm |
| Shared shader code | `WAVES`, then `GL` for noise and wind, and `LIT` for light, shadow, lamps, the beam and distance |
| Sky and cumulus | The far background |
| The headland | `curve` is the path, `WEST` and `EAST` are the shores, `STACKS` the rocks at sea. `ground(x,z)` gives the height anywhere |
| The sea | One mesh that follows you, with its own shader |
| Solid things | `Kit` collects shapes into one mesh, then draws it with ink lines |
| Lighthouse, cottage, boat | Each in its own block, in that order |
| Gorse, grass, spray, rain, gulls | Drawn with instancing and moved on the GPU |
| Painted shadows | `castShadows` |
| Camera and sound | `VIEW` for the three places, then surf, gulls, horn, thunder and concertina |

## Three easy first changes

1. **Start in the storm.** Near the end, change `setTime(START)` to `setTime('storm')`, then change `turning=0` right after it to `turning=.01`.
2. **Move a rock.** Each entry in `STACKS` is right, depth, radius and height. The sea, the foam and the grass adjust by themselves.
3. **Slow the lamp.** In `frame`, `ba` is the lamp's angle. `Math.PI/5` is one turn in ten seconds, and the lamp has two beams, so you see a flash every five.

## Link to one place

Add the name to the address: `#path`, `#boat` or `#gallery`.

## Check your change

`tools/test.py` opens the page in a real browser, uses the controls and reports errors and frame rate. It needs Python with Playwright, and it uses Direct3D, so it is set up for Windows.

```bash
pip install playwright
playwright install chromium
mkdir shots
python tools/test.py shots play look phone calm
python tools/test.py shots fps
```

The jobs are `play`, `look`, `phone`, `calm` and `fps`. Run `fps` on its own, or the other pages will slow it down.

`tools/shot.py` takes one picture: `python tools/shot.py shots/a.png,path,dusk,1280,720`.
