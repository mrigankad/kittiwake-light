# Paint a new hour

## The palette

Each hour is one entry in `SKY`. Colours are used exactly as written, so what you pick is what you see.

| Field | What it paints |
| --- | --- |
| `top` `mid` `low` | Sky, from high to the horizon |
| `glow` | The light around the sun or moon, and the glitter on the water |
| `lit` `shade` | What light and shadow do to every solid thing. They multiply its own colour |
| `fog` | What far things fade into |
| `s0` `s1` `s2` | The sea, from deep to shallow |
| `fo` | Foam and spray |
| `cl` `cs` | Clouds, lit and shaded |
| `g0` `g1` `g2` | Grass, dark to bright |
| `sun` | Direction the light comes from: right, up, towards you |
| `disc` | Where the sun or moon is drawn in the sky |
| `n` | How dark it is, from 0 to 1. Lamps and windows glow with it |
| `d` | 1 to draw the sun or moon, 0 to hide it |
| `r` | Storm, from 0 to 1: rain, wind, a heavier sea and lightning |
| `l` | 1 if the keeper lights the lamp at this hour |

## Add another one

1. Copy the `dusk` entry in `SKY`, rename it, for example `fog`, and change its colours.
2. Add an icon called `'t-fog'` to `ICON`.
3. Add a button beside the other five:

```html
<button id="t-fog" data-t="fog">Fog</button>
```

That's all. The shadows and the lamps follow by themselves.

**Tips**

- Give `shade` a clear hue. Blue shadows are most of what makes this look like animation rather than plain 3D.
- Keep `s0`, `s1` and `s2` far enough apart that you can see the bands in the water.
- Keep `sun` fairly low, with a middle number around 0.4, for long shadows across the path.

## Add a place to stand

Add an entry to `VIEW`. `p` is where you are, `t` is what you look at, and `f` is the lens angle.

```js
cove:{p:V(-17,6,18),t:V(8,14,-24),f:50}
```

This one looks up at the light from the shore, near the jetty. Then add a line to `SAY`, an icon called `'v-cove'`, and a button with `id="v-cove" data-v="cove"`. In the `keydown` handler, change both `3`s to the number of places you now have.

## Put a rock in the sea

Add a line to `STACKS`: right, depth, radius, height.

```js
[-30,-48,4,11]
```

The foam, the shallows and the shadow come with it. Keep new rocks a few boat lengths from `BX,BZ`, which is where the rowing boat floats, and inside the surveyed box `HB`, or the sea won't know they are there.
