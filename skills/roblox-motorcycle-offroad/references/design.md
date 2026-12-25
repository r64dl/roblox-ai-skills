# Motorcycles and off-road: deeper design

## Surfaces

Give each ground type a small record and read it from a ray under every wheel. The owner client applies it, and the server uses the same table to sanity check speeds.

```luau
export type Surface = { grip: number, drag: number, sink: number, roost: Color3 }

local SURFACES: { [Enum.Material]: Surface } = {
	[Enum.Material.Ground] = { grip = 0.85, drag = 0.05, sink = 0, roost = Color3.fromRGB(120, 90, 60) },
	[Enum.Material.Mud] = { grip = 0.45, drag = 0.35, sink = 0.6, roost = Color3.fromRGB(70, 50, 35) },
	[Enum.Material.Rock] = { grip = 1.0, drag = 0.02, sink = 0, roost = Color3.fromRGB(130, 130, 130) },
	[Enum.Material.Snow] = { grip = 0.5, drag = 0.15, sink = 0.3, roost = Color3.fromRGB(235, 240, 250) },
}
local DEFAULT: Surface = { grip = 0.9, drag = 0.02, sink = 0, roost = Color3.fromRGB(150, 150, 150) }

local function driveForce(material: Enum.Material, throttle: number, power: number, speed: number, gripBonus: number): number
	local surface = SURFACES[material] or DEFAULT
	local traction = math.clamp(surface.grip + gripBonus, 0.1, 1.1)
	return throttle * power * traction - surface.drag * speed * power * 0.02
end

return { driveForce = driveForce }
```

Technique should beat mud: a steady half throttle keeps grip, while full throttle spins the wheel and digs in. That single rule turns a slowdown into a skill.

## Off-road tools

- Low range trades top speed for torque on climbs.
- Differential lock stops one spinning wheel wasting power and makes turning wider.
- A winch is a rope constraint from the bumper to an anchor or a friend's truck, shortened slowly by the owner. Validate on the server that the anchor is within range and tagged.
- Lower tire pressure raises grip on rock and sand and lowers top speed.

Introduce one tool per trail so each has a moment where it solves a problem.

## Balance for bikes

A two-wheeled model is unstable on purpose. Most games cheat kindly: an align constraint holds the bike upright while grounded, and lean is a visual angle driven by speed and steering. Wheelies are a pitch target the rider pushes against, with the front dropping or looping out if held badly. Release the stabilizer on a hard impact and hand over to a ragdoll (`roblox-ragdoll`).

## Parts

| Part | Changes | Trade-off |
| --- | --- | --- |
| Tires | Grip per surface | Great on mud, loud and slow on road |
| Suspension | Landing forgiveness | Soft wallows at speed |
| Gearing | Pull or top speed | Cannot have both |
| Engine | Power | More wheelspin |
| Exhaust, paint, plate | Look and sound only | None |

Show a before and after bar in the garage, and give a free test ride on a short loop beside it.

## Trails and content

| Trail | Teaches | Signature moment |
| --- | --- | --- |
| Paddock | Throttle, brake, reset | A small tabletop jump |
| Woods | Lines and roots | A log crossing |
| Riverbed | Low range and patience | Water that drowns a careless engine |
| Quarry | Jumps in rhythm | A gap over a haul road |
| Summit | Winch and teamwork | A last ledge with a view |

Add secrets such as hidden parts or photo spots. Riders explore for them far longer than they chase money.

## Progression

Earn from finishing trails, banked style and helping a stuck player. Give the second vehicle within 20 minutes. Late goals are cosmetic sets, trail medals and a buildable ramp area.

## Social play and server size

Convoys, follow-the-leader and group photos carry these games. Servers of 12 to 24 keep trails from clogging. Turn collisions between vehicles off or make them gentle in busy zones with collision groups (`roblox-collision-groups`).

## Performance

- Use a few invisible wheels or ray suspension for physics and weld detailed meshes with collisions off.
- Do not simulate chain links, spokes or hoses. Animate them on clients near the bike.
- Spray and tracks are client effects with a hard limit per bike.
- Remove unattended vehicles after a minute or two.

## Controls

| Action | Keyboard | Gamepad | Touch |
| --- | --- | --- | --- |
| Throttle, brake | W, S | Triggers | Pedals on the right |
| Steer | A, D | Left stick | Arrows or stick on the left |
| Lean, wheelie | Up and down arrows | Left stick up and down | A large lean button |
| Trick in air | Q, E | Bumpers | Two trick buttons that appear in air |
| Reset | R | Y, held | A button that appears when tipped |

## Accessibility

Offer auto balance, auto gears, reduced camera shake and a fixed horizon camera. Do not show trail difficulty by color alone.

## First three updates

1. Week 1: recovery bugs, camera comfort and one new free trail.
2. Week 3: tire choice with a muddy map that rewards it.
3. Week 6: ghost times and a weekly trail where everyone rides the same stock bike.

## Checklist

- [ ] A new rider lands a jump in the first minute.
- [ ] Reset works from water, upside down and inside geometry.
- [ ] Each surface can be told apart by sound and spray.
- [ ] Stunt scores come only from the server.
- [ ] Ranked times use equal vehicles.
