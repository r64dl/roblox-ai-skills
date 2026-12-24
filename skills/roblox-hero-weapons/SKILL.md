---
name: roblox-hero-weapons
description: Design fantasy and sci-fi weapons with a themed silhouette, clean trims, glowing focal points and matching materials. Use for guns, swords, staffs, legendary skins and shop or crate items.
license: MIT
metadata:
  category: art
---

# Hero weapons

## Theme before detail

Pick one theme and turn it into **structure**, not stickers. For "deep sea": the stock *is* a tail, the sight *is* a fin, the energy core *is* a pearl held in a shell. A normal rifle with fish painted on it is a skin. A rifle that looks grown on the sea floor is a legendary.

Write five nouns from the theme, and give each a mechanical job:

| Job | Deep sea | Clockwork | Volcano |
| --- | --- | --- | --- |
| Muzzle | Angler jaw | Iris of gear teeth | Cracked vent |
| Core | Pearl in a shell | Mainspring | Lava behind glass |
| Magazine | Water tank | Key-wound drum | Ember canister |
| Sight | Fin | Folding lens | Split rock |
| Stock | Tail | Pendulum frame | Basalt columns |

## Keep it a believable weapon

The grip, trigger, magazine, barrel line and sight must sit where hands and eyes expect. Side view, as shares of the total length:

- Muzzle section 0.25 to 0.3
- Body 0.35 to 0.4
- Stock 0.25 to 0.3
- Height without the magazine 0.2 to 0.25
- Grip 0.07 to 0.1 wide, tilted back 15 to 20 degrees

One straight line runs from muzzle to shoulder. Curves may swing around it, but the line stays.

## Silhouette

- Long curves that swell and taper. Avoid parallel edges.
- **Negative space**: open gaps in the muzzle, body or stock. Floating parts belong in the gaps.
- Large, medium, small: three big shapes, five or six medium, details only near the core.
- Design the first-person view too. Players see the **back and top** all day: put a themed shape, a glow or an ammo readout there.
- From above it should be slim, with the core as the widest point.

## Color and trim

- Main body in two neighboring hues with a soft gradient, such as teal `#1F6F78` to sea green `#3FA796`.
- **One trim color** on every edge that divides two shapes, such as copper `#B87333`. Constant width. It guides the eye and hides seams.
- One glow color, such as amber `#FFB347`, at 5 to 10%, only where energy lives: core, magazine, vents.
- The brightest, most detailed spot is the core. Everything else is quieter.
- Fine line art follows the long curves and never crosses the trim.

## Hand-painted finish

1. Bake ambient occlusion and curvature.
2. Base colors, then a gradient from dark at the bottom to light at the top.
3. Light edges on trims, dark lines in the seams.
4. Soft cloudy variation in the large areas.
5. Metal at metalness 0 with painted highlights for a stylized look, or 1 with roughness 0.3 to 0.5 for a realistic one. Not both.

The glow: a separate Neon part, or an emissive mask on the `SurfaceAppearance`. Add a weak `PointLight` with range 6 to 8, only on the local player's own weapon.

## Budget

| Use | Triangles | Texture |
| --- | --- | --- |
| First-person model | 5,000 to 10,000 | 1024 |
| Third-person or dropped | 1,000 to 2,500 | 512 |
| Icon | Render of the first-person model | 512 |

Split off what moves: magazine, trigger, bolt, spinning or floating pieces. Set each pivot on its axis. Name attachments `Muzzle`, `Grip`, `Eject` and `Aim`.

## Floating parts from code

```luau
--!strict
local RunService = game:GetService("RunService")

type Spinner = { part: BasePart, weld: Weld, rest: CFrame, axis: Vector3, speed: number, bob: number }

-- Parts turn and hover. Charge (0 to 1) makes both faster.
local function animate(spinners: { Spinner }, getCharge: () -> number): RBXScriptConnection
	local clock = 0
	return RunService.PreRender:Connect(function(dt)
		clock += dt * (1 + getCharge() * 6)
		for index, spinner in spinners do
			local lift = math.sin(clock * 2 + index) * spinner.bob
			spinner.weld.C0 = spinner.rest * CFrame.new(0, lift, 0) * CFrame.fromAxisAngle(spinner.axis, clock * spinner.speed)
		end
	end)
end

return animate
```

## Show it

Render on plain mid-gray with the same light: side, both three-quarter views, front, back, top, and what the player sees when aiming. If it only looks good from the side, it is not finished.

## Check

- Recognizable as a 64-pixel black shape, and different from your other weapons.
- Theme is named correctly by someone who was not told.
- Sight line is clear, and the glow does not hide targets.
- Hands do not pass through the shapes in the idle and reload poses.

## Related skills

`roblox-art-direction`, `roblox-fps-viewmodel`, `roblox-guns-hitscan`, `roblox-energy-weapons`

## Official docs

- [General specifications](https://create.roblox.com/docs/art/modeling/specifications)
- [PBR textures](https://create.roblox.com/docs/art/modeling/surface-appearance)
- [In-game tools](https://create.roblox.com/docs/players/tools)
