--!strict
-- Servidor: es el único que toca la plata, el botín y la policía.

local DataStoreService = game:GetService("DataStoreService")
local PathfindingService = game:GetService("PathfindingService")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local Workspace = game:GetService("Workspace")

local shared = ReplicatedStorage:WaitForChild("Shared")
local Config = require(shared:WaitForChild("Config") :: ModuleScript) :: any
local Rules = require(shared:WaitForChild("Rules") :: ModuleScript) :: any

local remotes = ReplicatedStorage:WaitForChild("Remotes")
local notify = remotes:WaitForChild("Notify") :: RemoteEvent
local buyUpgrade = remotes:WaitForChild("BuyUpgrade") :: RemoteEvent

local map = Workspace:WaitForChild("Map")
local targetsFolder = map:WaitForChild("Targets")
local hideout = map:WaitForChild("HideoutZone") :: BasePart
local policeSpawn = map:WaitForChild("PoliceSpawn") :: BasePart

local copsFolder = Instance.new("Folder")
copsFolder.Name = "Police"
copsFolder.Parent = Workspace

type Cop = { model: Model?, gone: boolean }
type State = {
	cash: IntValue,
	carried: number,
	streak: number,
	upgrades: { [string]: number },
	robbing: string?,
	progress: number,
	cooldowns: { [string]: number },
	cops: { Cop },
	canSave: boolean,
}

local states: { [Player]: State } = {}

local store: DataStore? = nil
do
	local ok, result = pcall(function()
		return DataStoreService:GetDataStore("GolpeYFuga_v1")
	end)
	if ok then
		store = result
	end
end

local function rootOf(player: Player): BasePart?
	local character = player.Character
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	if not character or not humanoid or humanoid.Health <= 0 then
		return nil
	end
	return character:FindFirstChild("HumanoidRootPart") :: BasePart?
end

local function isInside(zone: BasePart, position: Vector3): boolean
	local offset = zone.CFrame:PointToObjectSpace(position)
	local half = zone.Size / 2
	return math.abs(offset.X) <= half.X and math.abs(offset.Y) <= half.Y and math.abs(offset.Z) <= half.Z
end

----------------------------------------------------------------------- Policía

local function canSee(from: Vector3, to: Vector3): boolean
	local params = RaycastParams.new()
	local ignore: { Instance } = { copsFolder }
	for _, p in Players:GetPlayers() do
		if p.Character then
			table.insert(ignore, p.Character)
		end
	end
	params.FilterType = Enum.RaycastFilterType.Exclude
	params.FilterDescendantsInstances = ignore
	params.RespectCanCollide = true
	return Workspace:Raycast(from, to - from, params) == nil
end

local function chase(cop: Cop, player: Player)
	local model = cop.model :: Model
	local humanoid = model:FindFirstChildOfClass("Humanoid") :: Humanoid
	local root = model:FindFirstChild("HumanoidRootPart") :: BasePart
	local path = PathfindingService:CreatePath({ AgentRadius = 2, AgentHeight = 5, WaypointSpacing = 8 })

	while not cop.gone and model.Parent do
		local target = rootOf(player)
		local state = states[player]
		if target and state then
			humanoid.WalkSpeed = Config.CopSpeeds[math.max(1, Rules.stars(state.streak, state.robbing ~= nil, #Config.CopSpeeds))]
			if canSee(root.Position, target.Position) then
				humanoid:MoveTo(target.Position)
			else
				local ok = pcall(function()
					path:ComputeAsync(root.Position, target.Position)
				end)
				local points: { PathWaypoint } = if ok then path:GetWaypoints() else {}
				local nextPoint = points[2]
				if cop.gone then
					break
				end
				if nextPoint then
					if nextPoint.Action == Enum.PathWaypointAction.Jump then
						humanoid.Jump = true
					end
					humanoid:MoveTo(nextPoint.Position)
				else
					humanoid:MoveTo(target.Position)
				end
			end
		end
		task.wait(0.2)
	end
end

local function spawnCop(cop: Cop, player: Player, index: number)
	local description = Instance.new("HumanoidDescription")
	local blue = Color3.fromRGB(30, 60, 160)
	description.HeadColor = Color3.fromRGB(234, 184, 146)
	description.TorsoColor = blue
	description.LeftArmColor = blue
	description.RightArmColor = blue
	description.LeftLegColor = Color3.fromRGB(20, 25, 50)
	description.RightLegColor = Color3.fromRGB(20, 25, 50)

	local ok, model = pcall(function()
		return Players:CreateHumanoidModelFromDescriptionAsync(description, Enum.HumanoidRigType.R15)
	end)
	if not ok then
		warn("No se pudo crear el policía: " .. tostring(model))
		local state = states[player]
		local i = state and table.find(state.cops, cop)
		if state and i then
			table.remove(state.cops, i)
		end
		return
	end
	if cop.gone then
		model:Destroy()
		return
	end

	model.Name = "Policia"
	cop.model = model
	model:PivotTo(policeSpawn.CFrame + Vector3.new(index * 6, 3, 0))
	model.Parent = copsFolder

	local root = model:FindFirstChild("HumanoidRootPart") :: BasePart
	root:SetNetworkOwner(nil)

	local humanoid = model:FindFirstChildOfClass("Humanoid") :: Humanoid
	humanoid.DisplayName = "POLICÍA"
	local animator = humanoid:FindFirstChildOfClass("Animator")
	if animator then
		pcall(function()
			local run = Instance.new("Animation")
			run.AnimationId = "rbxassetid://913376220" -- animación de correr estándar de Roblox
			local track = animator:LoadAnimation(run)
			track.Looped = true
			track:Play()
		end)
	end

	chase(cop, player)
end

local function clearCops(state: State)
	for _, cop in state.cops do
		cop.gone = true
		if cop.model then
			cop.model:Destroy()
		end
	end
	table.clear(state.cops)
end

local function syncCops(player: Player, state: State)
	if state.carried == 0 and not state.robbing then
		clearCops(state)
		return
	end
	local wanted = Rules.stars(state.streak, state.robbing ~= nil, #Config.CopSpeeds)
	while #state.cops < wanted do
		local cop: Cop = { model = nil, gone = false }
		table.insert(state.cops, cop)
		task.spawn(spawnCop, cop, player, #state.cops)
	end
end

----------------------------------------------------------------------- Jugador

local function setBag(player: Player, visible: boolean)
	local root = rootOf(player)
	if not root then
		return
	end
	local existing = root.Parent and root.Parent:FindFirstChild("LootBag")
	if visible and not existing then
		local bag = Instance.new("Part")
		bag.Name = "LootBag"
		bag.Shape = Enum.PartType.Ball
		bag.Size = Vector3.new(2.5, 2.5, 2.5)
		bag.Color = Color3.fromRGB(150, 110, 60)
		bag.CanCollide = false
		bag.Massless = true
		bag.CFrame = root.CFrame * CFrame.new(0, 0.5, 1.7)
		local weld = Instance.new("WeldConstraint")
		weld.Part0 = root
		weld.Part1 = bag
		weld.Parent = bag
		bag.Parent = root.Parent
	elseif not visible and existing then
		existing:Destroy()
	end
end

local function refresh(player: Player, state: State)
	local character = player.Character
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	if humanoid then
		humanoid.WalkSpeed = Rules.speed(
			Config.PlayerSpeed,
			state.upgrades.Shoes,
			Config.ShoesSpeedPerLevel,
			state.upgrades.Bag,
			Config.LootWeight,
			state.carried > 0
		)
	end
	setBag(player, state.carried > 0)
	player:SetAttribute("Carried", state.carried)
	player:SetAttribute("Streak", state.streak)
	player:SetAttribute("Stars", Rules.stars(state.streak, state.robbing ~= nil, #Config.CopSpeeds))
	player:SetAttribute("RobName", if state.robbing then Config.Targets[state.robbing].name else "")
	for _, id in Config.Upgrades do
		player:SetAttribute(id, state.upgrades[id])
	end
	syncCops(player, state)
end

local function loseRun(player: Player, state: State)
	state.carried = 0
	state.streak = 0
	state.robbing = nil
	state.progress = 0
	player:SetAttribute("Progress", 0)
	refresh(player, state)
end

local function onCharacter(player: Player, character: Model)
	local humanoid = character:WaitForChild("Humanoid") :: Humanoid
	character:WaitForChild("HumanoidRootPart")
	local state = states[player]
	if not state then
		return
	end
	humanoid.Died:Connect(function()
		loseRun(player, state)
	end)
	task.defer(refresh, player, state)
end

local function onPlayer(player: Player)
	local leaderstats = Instance.new("Folder")
	leaderstats.Name = "leaderstats"
	local cash = Instance.new("IntValue")
	cash.Name = "Plata"
	cash.Parent = leaderstats
	leaderstats.Parent = player

	local upgrades: { [string]: number } = {}
	for _, id in Config.Upgrades do
		upgrades[id] = 0
	end

	-- Si la carga falla no guardamos al salir, para no pisar el progreso real.
	local canSave = false
	if store then
		local ok, data = pcall(function()
			return (store :: DataStore):GetAsync("p_" .. player.UserId)
		end)
		canSave = ok
		if ok and type(data) == "table" then
			cash.Value = data.cash or 0
			for _, id in Config.Upgrades do
				upgrades[id] = (data.upgrades and data.upgrades[id]) or 0
			end
		elseif not ok then
			warn("Sin guardado en esta sesión: " .. tostring(data))
		end
	end
	if player.Parent ~= Players then
		return
	end

	local state: State = {
		cash = cash,
		carried = 0,
		streak = 0,
		upgrades = upgrades,
		robbing = nil,
		progress = 0,
		cooldowns = {},
		cops = {},
		canSave = canSave,
	}
	states[player] = state
	player.CharacterAdded:Connect(function(character)
		onCharacter(player, character)
	end)
	if player.Character then
		task.spawn(onCharacter, player, player.Character)
	end
end

local pendingSaves = 0

local function save(player: Player, state: State)
	if not store or not state.canSave then
		return
	end
	pendingSaves += 1
	local ok, err = pcall(function()
		(store :: DataStore):SetAsync("p_" .. player.UserId, { cash = state.cash.Value, upgrades = state.upgrades })
	end)
	if not ok then
		warn("No se pudo guardar: " .. tostring(err))
	end
	pendingSaves -= 1
end

Players.PlayerAdded:Connect(onPlayer)
for _, player in Players:GetPlayers() do
	task.spawn(onPlayer, player)
end

Players.PlayerRemoving:Connect(function(player)
	local state = states[player]
	if state then
		states[player] = nil
		clearCops(state)
		save(player, state)
	end
end)

game:BindToClose(function()
	for player, state in states do
		task.spawn(save, player, state)
	end
	while pendingSaves > 0 do
		task.wait()
	end
end)

----------------------------------------------------------------------- Robos

local function addSign(part: BasePart, text: string)
	local gui = Instance.new("BillboardGui")
	gui.Size = UDim2.fromOffset(220, 50)
	gui.StudsOffsetWorldSpace = Vector3.new(0, 14, 0)
	gui.AlwaysOnTop = true
	gui.MaxDistance = 400
	local label = Instance.new("TextLabel")
	label.Size = UDim2.fromScale(1, 1)
	label.BackgroundTransparency = 1
	label.Font = Enum.Font.GothamBlack
	label.TextColor3 = Color3.new(1, 1, 1)
	label.TextStrokeTransparency = 0
	label.TextScaled = true
	label.Text = text
	label.Parent = gui
	gui.Parent = part
end

for id, target in Config.Targets do
	local pad = targetsFolder:WaitForChild(id) :: BasePart
	addSign(pad, `{target.name}  ${target.reward}`)

	local image = Config.Images[id]
	if image and image ~= "" then
		local decal = Instance.new("Decal")
		decal.Texture = image
		decal.Face = Enum.NormalId.Back -- la cara que mira a la puerta
		decal.Parent = map:WaitForChild("Locales"):WaitForChild("Local" .. id):WaitForChild("Fondo")
	end

	local prompt = Instance.new("ProximityPrompt")
	prompt.ActionText = "Robar"
	prompt.ObjectText = target.name
	prompt.MaxActivationDistance = Config.RobRadius
	prompt.RequiresLineOfSight = false
	prompt.Parent = pad

	prompt.Triggered:Connect(function(player)
		local state = states[player]
		local root = rootOf(player)
		if not state or not root or state.robbing then
			return
		end
		if (root.Position - pad.Position).Magnitude > Config.RobRadius + 3 then
			return
		end
		local left = (state.cooldowns[id] or 0) - os.clock()
		if left > 0 then
			notify:FireClient(player, "info", `{target.name} vacío, volvé en {math.ceil(left)}s`)
			return
		end
		state.robbing = id
		state.progress = 0
		notify:FireClient(player, "alarm", "¡Sonó la alarma! No te alejes")
		refresh(player, state)
	end)
end
addSign(hideout, "GUARIDA")

----------------------------------------------------------------------- Bucle del juego

local function step(player: Player, state: State, dt: number)
	local root = rootOf(player)
	if not root then
		return
	end
	local inHideout = isInside(hideout, root.Position)
	player:SetAttribute("InHideout", inHideout)

	-- ¿Te agarraron?
	for _, cop in state.cops do
		local copRoot = cop.model and cop.model:FindFirstChild("HumanoidRootPart") :: BasePart?
		if copRoot and (copRoot.Position - root.Position).Magnitude <= Config.CatchDistance then
			local lost = state.carried
			loseRun(player, state)
			local character = player.Character :: Model
			character:PivotTo(hideout.CFrame)
			notify:FireClient(player, "busted", `¡Te atraparon! Perdiste ${lost}`)
			return
		end
	end

	local id = state.robbing
	if id then
		local target = Config.Targets[id]
		local pad = targetsFolder:FindFirstChild(id) :: BasePart
		if (root.Position - pad.Position).Magnitude > Config.RobRadius + 3 then
			state.robbing = nil
			state.progress = 0
			player:SetAttribute("Progress", 0)
			notify:FireClient(player, "info", "Robo cancelado")
			refresh(player, state)
		else
			local seconds = Rules.robSeconds(target.seconds, state.upgrades.Lockpick, Config.LockpickPerLevel)
			state.progress += dt / seconds
			player:SetAttribute("Progress", math.min(state.progress, 1))
			if state.progress >= 1 then
				local loot = Rules.reward(target.reward, state.streak, state.upgrades.Bag, Config.StreakBonus, Config.BagBonusPerLevel)
				state.carried += loot
				state.streak += 1
				state.robbing = nil
				state.progress = 0
				state.cooldowns[id] = os.clock() + target.cooldown
				player:SetAttribute("Progress", 0)
				notify:FireClient(player, "loot", `+${loot} en la mochila. ¡Escapá o seguí robando!`)
				refresh(player, state)
			end
		end
	end

	if inHideout and state.carried > 0 and not state.robbing then
		local amount = state.carried
		state.cash.Value += amount
		loseRun(player, state) -- vacía la mochila y saca a la policía
		notify:FireClient(player, "deposit", `¡Golpe completado! +${amount}`)
	end
end

RunService.Heartbeat:Connect(function(dt)
	for player, state in states do
		step(player, state, dt)
	end
end)

----------------------------------------------------------------------- Tienda

buyUpgrade.OnServerEvent:Connect(function(player, id: unknown)
	local state = states[player]
	local root = rootOf(player)
	if not state or not root or type(id) ~= "string" or state.upgrades[id] == nil then
		return
	end
	if not isInside(hideout, root.Position) then
		return
	end
	local cost = Rules.nextCost(state.upgrades[id], Config.UpgradeCosts)
	if not cost then
		notify:FireClient(player, "info", "Ya está al máximo")
		return
	end
	if state.cash.Value < cost then
		notify:FireClient(player, "info", `Te falta plata (${cost})`)
		return
	end
	state.cash.Value -= cost
	state.upgrades[id] += 1
	refresh(player, state)
	notify:FireClient(player, "buy", `{Config.UpgradeNames[id]} nivel {state.upgrades[id]}`)
end)
