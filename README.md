<a href="https://mrigankad.github.io/kittiwake-light/"><img src="assets/readme/hero.webp" alt="Kittiwake Light: a red and white lighthouse with its beam lit, a cottage, sheep and a stone path at dusk" width="100%"></a>

<p align="center">
  <a href="https://mrigankad.github.io/kittiwake-light/"><img src="https://img.shields.io/badge/sail_out-0C2A3D?style=for-the-badge" alt="Sail out to the live page"></a>
  <a href="https://threejs.org"><img src="https://img.shields.io/badge/three.js-r158-D8402C?style=for-the-badge&logo=threedotjs&logoColor=white" alt="three.js r158"></a>
  <img src="https://img.shields.io/badge/build_step-none-2C7F8C?style=for-the-badge" alt="No build step">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-B98524?style=for-the-badge" alt="MIT license"></a>
</p>

<p align="center">
  <b>A lighthouse on a sea cliff, in one HTML file.</b><br>
  Walk up the path, sit in the boat, then climb to the lamp and call in a storm.
</p>

<p align="center">
  <a href="#three-places-to-stand">Places</a> ·
  <a href="#four-hours-and-a-storm">Hours</a> ·
  <a href="#things-to-do">Things to do</a> ·
  <a href="#how-it-is-painted">How it's painted</a> ·
  <a href="#run-it">Run it</a> ·
  <a href="#make-it-yours">Make it yours</a> ·
  <a href="#docs">Docs</a>
</p>

<img src="assets/readme/walk.webp" alt="The camera leaves the cliff path, drops to the rowing boat, then climbs to the lamp gallery" width="100%">

There are no 3D models or image files behind this scene. The cliff, the lighthouse, the sheep and every blade of grass are built from code when the page opens, then painted with shaders that work in flat bands of colour, like an animation background. The surf, the gulls and the foghorn are made in the browser too.

The lamp keeps to its chart entry, **Fl W 5s 26m 17M**: one white flash every five seconds, 26 metres above the sea, seen from 17 nautical miles.

## Three places to stand

Tap a card to open the scene at that spot.

<table>
  <tr>
    <td width="33%"><a href="https://mrigankad.github.io/kittiwake-light/#path"><img src="assets/readme/card-path.webp" alt="The cliff path at dusk, with the lighthouse and cottage ahead"></a></td>
    <td width="33%"><a href="https://mrigankad.github.io/kittiwake-light/#boat"><img src="assets/readme/card-boat.webp" alt="Looking up at the lighthouse from the rowing boat by day"></a></td>
    <td width="33%"><a href="https://mrigankad.github.io/kittiwake-light/#gallery"><img src="assets/readme/card-gallery.webp" alt="The night sea and the rocks below, seen from the lamp gallery"></a></td>
  </tr>
  <tr>
    <td valign="top">Dry land, sea pinks and a wall to follow. Tap the sea and see what jumps.</td>
    <td valign="top">You ride the same waves you can see. Raise the swell if you dare.</td>
    <td valign="top">Twenty-six metres up, with the lens turning behind you.</td>
  </tr>
</table>

## Four hours and a storm

<img src="assets/readme/hours.webp" alt="One view of the cliff in five slices: dawn, day, dusk, night and storm" width="100%">

Each has its own sky, sea, sun and shadows. The keeper lights the lamp at dusk and puts it out in the morning, though you can overrule them. The storm brings rain, a heavy sea and now and then some lightning.

## Things to do

<table>
  <tr>
    <td width="50%" valign="top"><img src="assets/readme/clip-hour.webp" alt="The cliff changing from dawn to day, dusk and night"><br><b>Change the hour.</b> The light moves over the cliff and the sea takes on the new sky.</td>
    <td width="50%" valign="top"><img src="assets/readme/clip-lamp.webp" alt="The lighthouse beam turning across the night sky"><br><b>Mind the lamp.</b> The beam lights whatever it crosses: the cloud, the grass and the water.</td>
  </tr>
  <tr>
    <td valign="top"><img src="assets/readme/clip-storm.webp" alt="The rowing boat pitching in a storm"><br><b>Raise the swell.</b> Waves whiten, spray climbs the rocks and the boat pitches with them.</td>
    <td valign="top"><img src="assets/readme/clip-look.webp" alt="Looking left and right from the lamp gallery"><br><b>Look around.</b> Drag in any direction, from the boat, the path or the gallery rail.</td>
  </tr>
</table>

Sound the horn and the perched gulls leave together. Turn on the tune for a concertina jig that makes itself up as it goes.

It works with a mouse or by touch. The left and right arrow keys move between the three places, and the scene settles down if your system asks for reduced motion.

## How it is painted

<img src="assets/readme/stages.webp" alt="Four stages of the same view: wireframe shapes, flat colour with ink outlines, banded light with shadows, and the finished scene with grass, gulls and the lamp" width="100%">

These are real captures of each stage, taken from the running page.

1. **Shapes.** The headland is one height function. The lighthouse, cottage, boat and sheep come from small functions, merged into a few meshes.
2. **Ink.** A second copy of each solid, pushed out slightly and drawn inside out, leaves a dark line around every edge.
3. **Light.** The sun falls in hard bands rather than smooth shading. Shadows come from one picture of the scene taken from the sun's side.
4. **Life.** Some 54,000 tufts of grass, sea pinks, gorse, gulls and spray go in last, all moved by the same wind.

The sea is worth a closer look. It knows how deep the water is everywhere, so it turns pale over the shallows and breaks white where it meets rock.

At 1200 × 675 it ran at a steady 60 frames per second in all three places, storm included, on a laptop with integrated AMD Radeon graphics. If a machine can't keep up, the page lowers its resolution a little. [How it works](docs/how-it-works.md) covers the details.

## Run it

Download [`index.html`](index.html) and open it. That's the whole app.

To work on it with a local server:

```bash
git clone https://github.com/mrigankad/kittiwake-light.git
cd kittiwake-light
python -m http.server 8000
```

Then open <http://localhost:8000>. You need a browser with WebGL, plus a connection the first time so three.js and the fonts can load.

## Make it yours

Every colour in the scene comes from the `SKY` table, with one entry per hour. Change a few lines and the whole coast follows:

```js
dusk:{
  top:'#123a66', mid:'#3d8296', low:'#ffb765',                 // sky, from high to low
  s0:'#0e3a58', s1:'#1f6578', s2:'#63aa9d', fo:'#ffecd2',      // sea, from deep to shallow, then foam
  g0:'#15363c', g1:'#3f6a45', g2:'#dba843',                    // grass
  sun:[-.86,.36,.3],                                           // where the light comes from
  // ...
}
```

[Paint a new hour](docs/paint-a-new-hour.md) explains every field, then shows how to add another kind of weather, a new place to stand and more rocks in the sea.

## Icons included

<img src="assets/readme/icons.webp" alt="Eleven line icons: path, boat, gallery, dawn, day, dusk, night, storm, lamp, horn and tune" width="100%">

The page's eleven icons are in [`assets/icons`](assets/icons) as plain SVG files, under the same license.

## Docs

| Read this | When you want to |
| --- | --- |
| [Getting started](docs/getting-started.md) | Find your way around the code and make a first change |
| [Paint a new hour](docs/paint-a-new-hour.md) | Add your own time of day or viewpoint, or put a rock in the sea |
| [How it works](docs/how-it-works.md) | Understand the cliff, sea, lamp and sound |
| [Contributing](CONTRIBUTING.md) | Send an hour, a fix or an idea |

## Credits

Made by [Mriganka Dey](https://github.com/mrigankad), as the next scene after [Hanami Pass](https://github.com/mrigankad/hanami-pass). Built with [three.js](https://threejs.org). Lettering in [Alegreya](https://fonts.google.com/specimen/Alegreya) and [Alegreya Sans](https://fonts.google.com/specimen/Alegreya+Sans).

A kittiwake is a small gull that nests on sea cliffs. This light and its headland are imaginary, so please don't steer by them.

**More scenes:** [The Lint Trap](https://github.com/mrigankad/the-lint-trap) · [Hanami Pass](https://github.com/mrigankad/hanami-pass) · [Monsoon Chowk](https://github.com/mrigankad/monsoon-chowk) · [Snowline Halt](https://github.com/mrigankad/snowline-halt)

Released under the [MIT License](LICENSE).
