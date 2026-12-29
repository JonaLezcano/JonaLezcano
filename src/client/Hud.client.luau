--!strict
-- Interfaz: solo muestra lo que decide el servidor.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local SoundService = game:GetService("SoundService")

local shared = ReplicatedStorage:WaitForChild("Shared")
local Config = require(shared:WaitForChild("Config") :: ModuleScript) :: any
local Rules = require(shared:WaitForChild("Rules") :: ModuleScript) :: any

local remotes = ReplicatedStorage:WaitForChild("Remotes")
local notify = remotes:WaitForChild("Notify") :: RemoteEvent
local buyUpgrade = remotes:WaitForChild("BuyUpgrade") :: RemoteEvent

local player = Players.LocalPlayer
local cash = player:WaitForChild("leaderstats"):WaitForChild("Plata") :: IntValue

local gui = Instance.new("ScreenGui")
gui.Name = "Hud"
gui.ResetOnSpawn = false
gui.Parent = player:WaitForChild("PlayerGui")

local function panel(parent: Instance, position: UDim2, size: UDim2): Frame
	local frame = Instance.new("Frame")
	frame.AnchorPoint = Vector2.new(0.5, 0)
	frame.Position = position
	frame.Size = size
	frame.BackgroundColor3 = Color3.fromRGB(20, 20, 30)
	frame.BackgroundTransparency = 0.25
	frame.BorderSizePixel = 0
	Instance.new("UICorner").Parent = frame
	frame.Parent = parent
	return frame
end

local function text(parent: Instance, position: UDim2, size: UDim2): TextLabel
	local label = Instance.new("TextLabel")
	label.Position = position
	label.Size = size
	label.BackgroundTransparency = 1
	label.Font = Enum.Font.GothamBold
	label.TextColor3 = Color3.new(1, 1, 1)
	label.TextScaled = true
	label.Text = ""
	label.Parent = parent
	return label
end

local top = panel(gui, UDim2.fromScale(0.5, 0.01), UDim2.fromScale(0.6, 0.07))
local status = text(top, UDim2.fromScale(0.02, 0.15), UDim2.fromScale(0.96, 0.7))

local toast = text(gui, UDim2.fromScale(0.15, 0.16), UDim2.fromScale(0.7, 0.06))
toast.TextStrokeTransparency = 0

local bar = panel(gui, UDim2.fromScale(0.5, 0.7), UDim2.fromScale(0.4, 0.045))
local fill = Instance.new("Frame")
fill.BackgroundColor3 = Color3.fromRGB(255, 190, 40)
fill.BorderSizePixel = 0
fill.Parent = bar
local barLabel = text(bar, UDim2.fromScale(0, 0.1), UDim2.fromScale(1, 0.8))

local shop = panel(gui, UDim2.fromScale(0.5, 0.82), UDim2.fromScale(0.6, 0.09))
local buttons: { [string]: TextButton } = {}
for index, id in Config.Upgrades do
	local button = Instance.new("TextButton")
	button.Position = UDim2.fromScale((index - 1) / 3 + 0.01, 0.1)
	button.Size = UDim2.fromScale(1 / 3 - 0.02, 0.8)
	button.BackgroundColor3 = Color3.fromRGB(40, 140, 80)
	button.Font = Enum.Font.GothamBold
	button.TextColor3 = Color3.new(1, 1, 1)
	button.TextScaled = true
	Instance.new("UICorner").Parent = button
	button.Activated:Connect(function()
		buyUpgrade:FireServer(id)
	end)
	button.Parent = shop
	buttons[id] = button
end

local function number(name: string): number
	return (player:GetAttribute(name) :: number?) or 0
end

local function update()
	local stars = number("Stars")
	status.Text = `Plata ${cash.Value}   |   Mochila ${number("Carried")}   |   Racha x{number("Streak")}   |   {string.rep("★", stars)}{string.rep("☆", #Config.CopSpeeds - stars)}`

	local progress = number("Progress")
	bar.Visible = progress > 0
	fill.Size = UDim2.fromScale(progress, 1)
	barLabel.Text = `Robando {player:GetAttribute("RobName") or ""}...`

	shop.Visible = player:GetAttribute("InHideout") == true
	for id, button in buttons do
		local level = number(id)
		local cost = Rules.nextCost(level, Config.UpgradeCosts)
		button.Text = `{Config.UpgradeNames[id]} {level}\n{if cost then "$" .. cost else "MÁX"}`
	end
end

player.AttributeChanged:Connect(update)
cash.Changed:Connect(update)
update()

local function sound(id: string, looped: boolean)
	if id == "" then
		return
	end
	local instance = Instance.new("Sound")
	instance.SoundId = id
	instance.Looped = looped
	instance.Volume = if looped then 0.3 else 0.8
	instance.Parent = SoundService
	if not looped then
		instance.Ended:Once(function()
			instance:Destroy()
		end)
	end
	instance:Play()
end
sound(Config.Sounds.music, true)

local version = 0
local function show(message: string)
	version += 1
	local mine = version
	toast.Text = message
	task.delay(3, function()
		if version == mine then
			toast.Text = ""
		end
	end)
end

notify.OnClientEvent:Connect(function(kind: string, message: string)
	show(message)
	sound(Config.Sounds[kind] or "", false)
end)

show("Robá, escapá y volvé a la guarida para cobrar")
