-- Auto Stance: a spell that needs another stance or form switches to it.
local _, FT = ...
local db = TweaksDB

local _, class = UnitClass("player")
if class ~= "WARRIOR" and class ~= "DRUID" then return end -- no row on the page either

-- "Must be in Battle Stance, Defensive Stance" (GlobalStrings.lua) as a pattern.
local NEEDS = "^" .. string.gsub(string.gsub(SPELL_FAILED_ONLY_SHAPESHIFT, "([%(%)%.%+%-%*%?%[%]%^%$])", "%%%1"),
    "%%s", "(.+)") .. "$"

-- The error's text names the forms: the client is English only. NamPower's
-- SPELL_FAILED_SELF and the spell's `stances` (DBC_FIELDS.md) would name them too, in
-- more code and with a second DLL. ClassicAPI's autoUnshift only leaves a form
-- (### Stand, dismount and form settings).
local function Needed(message)
    local forms = type(message) == "string" and string.match(message, NEEDS)
    return forms and ", " .. forms .. ","
end

local stance = CreateFrame("Frame")
stance:SetScript("OnEvent", function(_, _, message)
    local forms = Needed(message)
    if not forms then return end
    for i = 1, GetNumShapeshiftForms() do -- vanillaforge-ignore: shapeshift-form-loop (the form a failed cast needs)
        local _, name, active, castable = GetShapeshiftFormInfo(i)
        if not active and castable and string.find(forms, ", " .. name .. ",", 1, true) then
            return CastShapeshiftForm(i)
        end
    end
end)

function FT.apply.autoStance()
    if db.autoStance then stance:RegisterEvent("UI_ERROR_MESSAGE") else stance:UnregisterEvent("UI_ERROR_MESSAGE") end
end
FT.apply.autoStance()
