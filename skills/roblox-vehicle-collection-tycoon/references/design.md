# Vehicle collection tycoons: deeper design

## Data model

```luau
export type VehicleDef = { name: string, class: string, price: number, speed: number, handling: number, rarity: string }
export type OwnedCar = { id: string, model: string, condition: number, paint: string, upgrades: { [string]: number }, locked: boolean }

export type GarageProfile = {
	version: number,
	cash: number,
	nextId: number,
	cars: { [string]: OwnedCar },
	displayed: { string },
	equipped: string?,
	slots: number,
}

local function incomePerMinute(def: VehicleDef, car: OwnedCar): number
	return math.floor(def.price * (0.5 + 0.5 * car.condition) / 30)
end

return { incomePerMinute = incomePerMinute }
```

Use string keys for ids so the table saves cleanly. Definitions live in one shared module, and saves store only what differs per car.

## Spawning a car

Clone the chosen model from `ServerStorage`, delete the previous one, seat the driver and let them own its physics. Remove it when the player leaves. Only the owner may sit in the driver seat.

```luau
local spawned: { [Player]: Model } = {}

local function spawnCar(player: Player, template: Model, pad: CFrame)
	local old = spawned[player]
	if old then
		old:Destroy()
	end
	local car = template:Clone()
	car:PivotTo(pad + Vector3.new(0, 3, 0))
	car:SetAttribute("Owner", player.UserId)
	car.Parent = workspace
	local seat = car:FindFirstChildWhichIsA("VehicleSeat", true)
	if seat and not seat.Anchored then
		seat:SetNetworkOwner(player)
	end
	spawned[player] = car
end

game:GetService("Players").PlayerRemoving:Connect(function(player)
	local car = spawned[player]
	if car then
		car:Destroy()
		spawned[player] = nil
	end
end)

return spawnCar
```

A driver who owns the physics can cheat their speed, so any race or delivery reward needs server distance and time checks.

## Second mechanic: live auctions

The server holds the car, the highest bid and the deadline. A bid must beat the current one by a minimum step and be covered by cash. Take the money only when the auction closes, and check again that the winner still has it and is still here. A bid in the last five seconds adds five seconds. Show hints (age, engine sound, a peek under the cover) that are truthful.

## Content plan

| Class | Role | Unlock |
| --- | --- | --- |
| Hatch and scooter | First drive | Start |
| Pickup and van | Delivery jobs | First hour |
| Sports and classic | Display value | Lot upgrade |
| Off-road | A dirt region | Map unlock |
| Concept | Events | Weekly |

Every class needs a reason to drive it. Give each car a silhouette you can recognize from far away.

## Progression

- Collection book by class with a reward for each complete page.
- Showroom floors and themes as long sinks.
- Restoration levels unlock harder wrecks.
- A rebirth that moves the business to a new town and keeps favorites.

## Server size and social play

Six to eight showrooms plus a shared road. A car meet area with a vote button gives collectors an audience. Trading needs a two-step confirm and a log (`roblox-trading`). Visitors can test drive with the owner's permission.

## Performance

- Displayed cars are anchored, simplified models.
- Limit part count per car and share meshes.
- Stream the map and tune for the fastest car, since speed loads new areas quickly.
- One active car per player.

## Controls and accessibility

- Touch: the default vehicle controls plus horn, exit and reset buttons clear of the thumbs.
- Gamepad: triggers for throttle and brake, stick to steer.
- An automatic flip and unstuck option.
- Camera settings for field of view and shake.

## First three updates

1. Week 1: handling fixes and five cars.
2. Week 3: auctions or restoration, whichever you lack.
3. Week 6: car meets and limited seasonal paints that return each year.

## Checklist

- [ ] Every price comes from the server.
- [ ] One car per player in the world.
- [ ] Selling needs a clear confirm for rare cars.
- [ ] No real brands or badges.
- [ ] Display, drive and sell each feel worthwhile.

## Price feel

Keep the numbers readable. A player should be able to say whether a wreck is a good deal before buying it, so show its likely repair cost range and the usual sale price of that model. Let surprise come from condition and rare paint, not from hidden fees. When the economy drifts, change catalog prices in one place and leave saved cars alone.
