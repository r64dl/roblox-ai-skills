---
name: roblox-art-direction
description: Turn reference images or a vague idea into a clear style brief, then judge the result against it. Use when someone shares a picture and says make it like this, or when a build looks generic.
license: MIT
metadata:
  category: art
---

# Art direction

Most weak builds fail before any part is placed, because nobody decided what the picture should do. Look first, write the brief, then build.

## Read a reference

Look at the image at full size, then very small, then in grayscale. Write down what you see, not what you expect:

1. **Focal point.** What do you see first? What makes it win: brightness, saturation, size, contrast or lines leading to it?
2. **Silhouette.** Fill the subject with black in your mind. Can you still name it? List the three shapes that make it recognizable.
3. **Proportions.** Measure in units of the subject itself: "the head is a sixth of the height", "the blade is a third of the length". Never guess in studs first.
4. **Shape language.** Round, blocky, spiky or curved? How thick is the thinnest piece?
5. **Values.** Three groups: light, middle, dark. Which one covers most of the image?
6. **Palette.** Pick the colors with an eyedropper. Give each a job and a share: base 60%, second 30%, accent 10%.
7. **Surface.** Flat color, gradient, hand-painted or realistic? Where are the edges worn or lit?
8. **Light.** Direction, warmth, softness, shadow color, fog color.
9. **Detail rhythm.** Where is it busy, and where is it calm on purpose?
10. **Camera.** Height, angle and field of view. A build made for one camera can look poor from another.

## The brief

Fill this in, and show it before building anything large:

```
Goal:        what the player should feel or notice
Style:       three words, such as "chunky, warm, handmade"
Focal point: one thing
Shapes:      main shape + contrast shape
Palette:     5 to 7 hex colors, each with a job
Surface:     one treatment for everything
Light:       key, fill, fog
Scale:       in player heights (a player is about 5.5 studs)
Budget:      parts, triangles, lights, emitters
Will not:    two things this style never does
```

## Build in passes

1. **Blockout** with plain gray parts at the right scale, seen from the player's camera. Do not go on until the silhouette reads.
2. **Big color and light.** Three to five flat colors and the final lighting. It should already look good here.
3. **Medium shapes**: trims, layers, secondary silhouettes.
4. **Small detail**, only near the focal point and where players walk.
5. **Life**: slow movement, particles, sound.
6. **Cut.** Remove whatever does not help the focal point.

If pass 2 looks weak, more detail will not save it. Go back.

## Judge it honestly

Take a screenshot and compare it with the reference side by side. Score each from 1 to 5, and fix the lowest first:

| Check | A 5 looks like |
| --- | --- |
| Reads small | You can name it at 100 pixels wide |
| Focal point | Everyone points to the same thing |
| Values | Subject separates from the background in grayscale |
| Palette | No color without a job |
| Proportion | Measured ratios match the brief |
| Cohesion | Every object could come from one artist |
| Detail rhythm | Calm areas exist |
| Player view | It still works at 5 studs and at 150 studs |

Say what is missing in plain words. "The roof is too thin and every rock is the same size" is useful. "Looks great" is not.

## Learn, do not copy

Take the lessons from a reference: ratios, light, rhythm. Do not remake someone's exact character, logo, model or screenshot, and do not use characters from films, games or anime without a licence. Change the theme, the silhouette and at least two of the key shapes, so that the result is your own.

## Related skills

`roblox-low-poly-dioramas`, `roblox-hero-landmarks`, `roblox-prop-kits`, `roblox-stylized-landscapes`, `roblox-creature-design`, `roblox-hero-weapons`, `roblox-cinematic-vfx`, `roblox-showcase-ui`

## Official docs

- [Texture specifications](https://create.roblox.com/docs/art/modeling/texture-specifications)
- [Global lighting](https://create.roblox.com/docs/environment/lighting)
- [Intellectual property for avatar items](https://create.roblox.com/docs/marketplace/intellectual-property)
