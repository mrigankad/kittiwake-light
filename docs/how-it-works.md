# How it works

![Four stages of the same view](../assets/readme/stages.webp)

## Colour

Three.js normally mixes colour in linear light, the way a camera would. This page turns that off and mixes the painted colours directly, so a palette behaves like paint. Every material reads the same shared set of colours, which is why changing the hour changes everything at once.

## The headland

`ground(x,z)` gives the height of the land at any point. It starts from the path, measures how far inland the point is from two hand-placed shorelines, and steps the edge down in ledges to make the cliff. The rocks at sea come from the same function. Grass, sheep, fence posts and gulls all ask it where the ground is.

## The sea

The water is a round sheet centred on the camera, fine near you and coarse towards the horizon. `WAVES` holds four waves with sharp crests and long troughs.

The height of the land is also stored in a small texture. The sea reads it to learn how deep it is at each point. Shallow water turns pale, waves flatten as they come in, and foam lines run parallel to the shore.

The boat reads the same four waves in code. It samples them at the bow, the stern and both sides, then rises and tilts to match, so what you feel from the seat is the sea you see.

## The lamp

The lens makes one turn in ten seconds and throws two beams, which gives a flash every five. The beam is drawn in the sky, and every surface also checks whether the beam is crossing it, so grass, cloud and water light up as it passes.

## Ink, light and shadow

Each solid mesh is drawn twice. The second copy is pushed outwards a little and only its back faces are drawn, so it shows as a thin dark edge.

Light is cut into bands with a hard step between them. For shadows, the page renders the scene once from the sun's side and keeps only the depth. A surface further from the sun than that depth is in shadow. This picture is only redrawn while the hour is changing.

## Gulls and grass

Each gull has a circle to fly, and some also have a perch. One number, the alarm, blends every perched bird from its post into the air, each a moment after the last. The horn only raises that number.

The grass is one small tuft drawn tens of thousands of times. Gusts are drifting noise, shared by the grass, the flowers and the light on the hill, so you can watch a gust cross the headland.

## Sound

Nothing is recorded. The surf is filtered noise that swells with the waves. The foghorn is four low sawtooth notes through a filter that opens and closes, two of them slightly apart so they beat. The concertina plays a slow jig in D dorian and picks its melody as it goes, leaning towards the chord under each strong beat.

## Keeping up

If frames stay slow for a while, the page lowers its resolution by a fifth, up to three times. If your system asks for reduced motion, the sea stands still, there is no lightning, and changes happen at once.
