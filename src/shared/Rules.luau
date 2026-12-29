--!strict
-- Reglas puras del juego (sin nada de Roblox), para poder probarlas solas.

local Rules = {}

function Rules.reward(base: number, streak: number, bagLevel: number, streakBonus: number, bagBonus: number): number
	return math.floor(base * (1 + streak * streakBonus) * (1 + bagLevel * bagBonus) + 0.5)
end

function Rules.robSeconds(base: number, lockpickLevel: number, perLevel: number): number
	return base * (1 - lockpickLevel * perLevel)
end

function Rules.speed(base: number, shoes: number, perShoe: number, bag: number, weight: number, carrying: boolean): number
	local penalty = if carrying then math.max(0, weight - bag) else 0
	return base + shoes * perShoe - penalty
end

function Rules.stars(streak: number, robbing: boolean, maxStars: number): number
	local heat = streak + (if robbing then 1 else 0)
	return math.min(heat, maxStars)
end

-- Devuelve el costo del próximo nivel, o nil si ya está al máximo.
function Rules.nextCost(level: number, costs: { number }): number?
	return costs[level + 1]
end

return Rules
