--!strict
-- Todo lo que vamos a ajustar (precios, velocidades, tiempos, sonidos) está acá.

local Config = {}

export type Target = { name: string, reward: number, seconds: number, cooldown: number }

Config.Targets = {
	Kiosco = { name = "Kiosco", reward = 100, seconds = 3, cooldown = 15 },
	Joyeria = { name = "Joyería", reward = 350, seconds = 6, cooldown = 30 },
	Banco = { name = "Banco", reward = 1000, seconds = 10, cooldown = 60 },
} :: { [string]: Target }

-- Racha: cada robo sin volver a la guarida suma este extra al siguiente botín.
Config.StreakBonus = 0.25

Config.PlayerSpeed = 18
Config.ShoesSpeedPerLevel = 2
Config.LootWeight = 3 -- velocidad que perdés cargando botín (la mochila la reduce)
Config.BagBonusPerLevel = 0.10
Config.LockpickPerLevel = 0.15 -- cuánto acorta el robo cada nivel de ganzúa

Config.CopSpeeds = { 13, 15, 17 } -- según estrellas (1, 2, 3)
Config.CatchDistance = 5
Config.RobRadius = 10

Config.UpgradeCosts = { 250, 750, 2000 }
Config.Upgrades = { "Shoes", "Bag", "Lockpick" }
Config.UpgradeNames = { Shoes = "Zapatillas", Bag = "Mochila", Lockpick = "Ganzúa" }

-- Imagen en la pared del fondo de cada local (vacío = sin imagen).
Config.Images = {
	Kiosco = "",
	Joyeria = "",
	Banco = "",
} :: { [string]: string }

-- Pegá acá los IDs cuando subas los audios a Roblox, ej: "rbxassetid://123456789"
Config.Sounds = {
	music = "",
	alarm = "",
	loot = "",
	deposit = "",
	busted = "",
	buy = "",
}

return Config
