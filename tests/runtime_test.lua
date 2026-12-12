local W = assert(loadfile(ROOT .. "/tests/wow_mock.lua"))()
PASSED = 0
local function test(name, fn) fn(); PASSED = PASSED + 1; print("PASS " .. name) end
local function tinted() return QuestFrameDetailPanel.Bg.color and not W.N.Model.SameColor(QuestFrameDetailPanel.Bg.color,{1,1,1,1}) end
local function normal() return W.N.Model.SameColor({QuestFrameDetailPanel.Bg:GetVertexColor()},{1,1,1,1}) end

test("SavedVariables initialize only at matching addon load", function()
    local saved = {version=1, enabled=false}; local N = W.Reset({saved=saved}); W.Event("ADDON_LOADED", "OtherAddon")
    assert(FindAnUpgradeDB == saved and not N.Core.ready); W.Event("ADDON_LOADED", "FindAnUpgrade"); assert(not N.Core.profile.enabled)
end)

test("disabled and unsupported source callbacks never resolve providers",function()
    for _,config in ipairs({{saved={version=3,enabled=false}},{interface=120001}}) do
        local N=W.Init(config);local reads=0
        N.Providers.ResolveRows=function()reads=reads+1;return {} end;N.Providers.ForNPC=N.Providers.ResolveRows
        W.guid,W.npcGuid="Creature-0-0-0-0-54-00000001","Creature-0-0-0-0-54-00000001"
        C_GossipInfo={GetAvailableQuests=function()reads=reads+1;return {{questID=9}} end}
        W.Event("GOSSIP_SHOW");N.Sources:NPC();N.Sources:Pin(W.Object(),9)
        local icon,tip=W.Object(),W.Object();icon.texture=W.Object();icon.data={Id=9,Type="available"}
        tip._owner=icon;tip._Rebuild=function()end;tip.questOrder={[9]=true};N.Questie:Observe(tip);tip._Rebuild=function()end
        N.Questie:Shown(icon,tip)
        assert(reads==0 and N.Sources.gossip==nil and not N.Sources.current)
    end
end)

test("disabled Questie NPC callback returns before unit and provider reads",function()
    local N=W.Init({saved={version=3,enabled=false}});local reads=0
    Questie={db={profile={enableTooltips=true,showQuestsInNpcTooltip=true}}};N.Questie.units={lastGametooltipUnit="Giver",lastGametooltipType="monster"}
    local tip=W.Object();tip.GetUnit=function()reads=reads+1;return "Giver","mouseover" end
    N.Sources.NPC=function()reads=reads+1 end;N.Questie:UnitShown(tip);assert(reads==0)
end)
test("known new native offer tints while old and unknown offers stay normal", function()
    W.Init(); W.Offer(92124); assert(tinted()); W.Offer(783); assert(normal()); W.Offer(10000000); assert(normal())
end)
test("all five mixed title groups honor exact variants", function()
    W.Init()
    for _,pair in ipairs({{286,98189},{356,99156},{921,98046},{932,98403},{422,98298}}) do
        W.Offer(pair[2]); assert(tinted()); W.Offer(pair[1]); assert(tinted() == (W.N.Model.Status(pair[1]) == "verifiedUpdated"))
    end
end)
test("secure post-hooks preserve return values and native scripts", function()
    W.Init(); local result, number = QuestInfo_Display({}, {}); assert(result == "native-return" and number == 123)
    assert(#QuestFrameDetailPanel.hooks.OnShow == 1 and W.hooks.QuestInfo_Display == 1 and W.nativeMutations == 0)
end)
test("repeated native renders never compound the tint", function()
    W.Init(); W.Offer(92124); local r = QuestFrameDetailPanel.Bg.color[1]; local frames=#W.frames
    for _=1,1000 do W.Offer(92124) end; assert(math.abs(QuestFrameDetailPanel.Bg.color[1] - r) < .00001 and #W.frames == frames)
end)
test("close detail panel restores original background", function() W.Init(); W.Offer(92124); W.Close(); assert(normal() and W.N.Core.questId == nil) end)
test("close parent frame restores original background", function() W.Init(); W.Offer(92124); QuestFrame:Fire("OnHide"); assert(normal()) end)
for _,event in ipairs({"QUEST_FINISHED","QUEST_GREETING","QUEST_PROGRESS","QUEST_COMPLETE","GOSSIP_SHOW","PLAYER_ENTERING_WORLD"}) do
    test(event .. " clears the offer", function() W.Init(); W.Offer(92124); W.Event(event); assert(normal() and W.N.Core.questId == nil) end)
end
test("native contrast mode is preserved", function() W.Init(); W.contrast=true; W.Offer(92124); assert(normal() and W.writes==0) end)
test("enabling contrast during an offer removes tint", function() W.Init(); W.Offer(92124); W.contrast=true; QuestInfo_Display(QUEST_TEMPLATE_DETAIL,QuestDetailScrollChildFrame); assert(normal()) end)
test("quest log and reward rerenders cannot recolor offers", function() W.Init(); W.Offer(92124); local writes=W.writes; QuestInfo_Display({},QuestDetailScrollChildFrame); QuestInfo_Display(QUEST_TEMPLATE_DETAIL,{}); assert(W.writes==writes) end)
test("native nonwhite color and alpha are preserved on reset", function()
    W.Init(); local bg=QuestFrameDetailPanel.Bg; bg.color={.8,.7,.6,.4}; W.Offer(92124); assert(bg.color[4]==.4); W.Close(); assert(W.N.Model.SameColor(bg.color,{.8,.7,.6,.4}))
end)
test("later third-party color ownership is respected", function() W.Init(); W.Offer(92124); local bg=QuestFrameDetailPanel.Bg; bg.color={.5,.6,.7,.8}; W.Close(); assert(bg.color[1]==.5 and bg.color[4]==.8) end)
test("visible native alternate material regions are tinted and restored", function()
    W.Init(); QuestFrameDetailPanel.MaterialTopLeft.shown=true; W.Offer(92124); assert(QuestFrameDetailPanel.MaterialTopLeft.color[2]<1); W.Close(); assert(QuestFrameDetailPanel.MaterialTopLeft.color[1]==1)
end)
test("forbidden textures are left alone", function() W.Init(); QuestFrameDetailPanel.Bg.forbidden=true; W.Offer(92124); assert(W.writes==0) end)
test("secret texture color is left alone", function() W.Init(); QuestFrameDetailPanel.Bg.colorSecret=true; W.Offer(92124); assert(W.writes==0) end)
test("unavailable texture setter cannot abort native offer", function() W.Init(); QuestFrameDetailPanel.Bg.failWrite=true; W.Offer(92124); assert(W.N.Core.questId==92124) end)
test("temporarily blocked restoration is retried without compounding", function()
    W.Init(); W.Offer(92124); local bg=QuestFrameDetailPanel.Bg; local before=bg.color[1]; bg.failWrite=true; W.Close()
    assert(W.N.UI.owned[bg]); W.Offer(92124); assert(bg.color[1]==before); bg.failWrite=false; W.N.Core:Reset(); assert(normal() and not next(W.N.UI.owned))
end)
test("combat recovery restores old offer after a blocked setter", function()
    W.Init(); W.Offer(92124); local bg=QuestFrameDetailPanel.Bg; bg.failWrite=true; W.Offer(783)
    assert(tinted() and W.N.Core.questId==nil and W.N.UI.owned[bg]); bg.failWrite=false
    W.Event("PLAYER_REGEN_ENABLED"); assert(normal() and not next(W.N.UI.owned))
end)
test("combat recovery restores old offer after secret color readback", function()
    W.Init(); W.Offer(92124); local bg=QuestFrameDetailPanel.Bg; bg.colorSecret=true; W.Offer(783)
    assert(W.N.Core.questId==nil and W.N.UI.owned[bg]); bg.colorSecret=false
    W.Event("PLAYER_REGEN_ENABLED"); assert(normal() and not next(W.N.UI.owned))
end)
test("unreadable and malformed quest IDs restore old tint", function()
    W.Init(); W.Offer(92124); W.Offer(W.secret); assert(normal()); W.Offer("92124"); assert(normal()); W.Offer(0); assert(normal())
end)
test("throwing quest API restores safely", function() W.Init(); W.Offer(92124); GetQuestID=function() error("unavailable") end; W.N.Core:Refresh(); assert(normal()) end)
test("disable applies immediately and persists", function() W.Init(); W.Offer(92124); SlashCmdList.FINDANUPGRADE_SND_FINDANUPGRADE("off"); assert(normal() and not FindAnUpgradeDB.enabled); SlashCmdList.FINDANUPGRADE_SND_FINDANUPGRADE("on"); assert(tinted()) end)
test("future SavedVariables are preserved and cannot be edited", function()
    local saved={version=9,enabled=false,preset="future"}; W.Init({saved=saved}); W.N.Core:Change("enabled",false); W.N.Core:Defaults(); W.Offer(92124)
    assert(FindAnUpgradeDB==saved and saved.preset=="future" and W.N.Core.readOnly and not tinted())
end)
test("unsupported interface never attaches native hooks", function() W.Init({interface=120001}); W.Offer(92124); assert(not tinted() and not next(W.hooks)) end)
test("startup in combat defers hook attachment", function()
    W.Init({combat=true}); assert(not next(W.hooks)); W.combat=false; W.Event("PLAYER_REGEN_ENABLED"); W.Offer(92124); assert(tinted())
end)
test("cosmetic reset during combat avoids protected mutations", function() W.Init(); W.Offer(92124); W.combat=true; W.Offer(783); assert(normal() and W.nativeMutations==0) end)
test("late native addon load attaches hooks once", function()
    W.Reset(); QuestFrameDetailPanel=nil; W.Event("ADDON_LOADED","FindAnUpgrade"); assert(not W.N.Core.hooked)
    QuestFrameDetailPanel=W.Object(true); QuestFrameDetailPanel.Bg=W.Object(true); W.Event("ADDON_LOADED","Blizzard_UIPanels_Game"); assert(W.N.Core.hooked); W.Event("PLAYER_LOGIN"); assert(W.hooks.QuestInfo_Display==1)
end)
test("settings match appearance and remain lazy/cached", function()
    W.Init(); assert(not W.N.Options.frame); SlashCmdList.FINDANUPGRADE_SND_FINDANUPGRADE("opts"); local O=W.N.Options; assert(O.frame.template=="BackdropTemplate" and O.frame.width==620)
    O.modifier.menu.entries[2].callback(); assert(FindAnUpgradeDB.modifier=="CTRL"); O.sliders.strength:SetValue(80); assert(FindAnUpgradeDB.strength==.8)
    local count=#W.frames; SlashCmdList.FINDANUPGRADE_SND_FINDANUPGRADE("opts"); SlashCmdList.FINDANUPGRADE_SND_FINDANUPGRADE("opts"); assert(#W.frames==count)
end)
test("settings fall back when the native tooltip family path is unavailable", function()
    W.Init(); W.missingFont="missing.ttf"; GameTooltipText.font={"missing.ttf",12,""}
    SlashCmdList.FINDANUPGRADE_SND_FINDANUPGRADE("opts"); assert(W.N.Options.texts[1].object:GetFont()==STANDARD_TEXT_FONT)
end)
test("unprotected settings open in combat and fit small screens", function()
    W.Init(); W.combat=true; SlashCmdList.FINDANUPGRADE_SND_FINDANUPGRADE("opts"); assert(W.N.Options.frame:IsShown() and W.nativeMutations==0)
    UIParent.width=640; UIParent.height=360; W.Event("UI_SCALE_CHANGED")
    local O=W.N.Options
    assert(O.frame:GetWidth()*O.frame:GetScale()<=616+.01 and O.frame:GetHeight()*O.frame:GetScale()<=336+.01)
    assert(O.frame:GetScale()>.99 and O.maximum>0 and O.bar:IsShown() and W.nativeMutations==0)
end)
test("native quest text font and native frame geometry are untouched", function()
    W.Init(); local path,size=QuestInfoDescriptionText:GetFont(); W.Offer(92124); assert(QuestInfoDescriptionText:GetFont()==path and W.nativeMutations==0 and not QuestInfoDescriptionText.fontWrites)
end)

-- A same-value SlashCmdList assignment taints Blizzard's chat dispatch. Trap
-- global writes at the real registration entry point; this is not a taint emulator.
test("SND startup and logout preserve Blizzard's slash registry",function()
    local N=W.Reset();local registry=SlashCmdList;local native=function()end
    registry.PVP=native
    setfenv(N.App.Slash,setmetatable({}, {__index=_G,__newindex=function(_,key)
        error("unexpected global write: "..key)
    end}))
    W.Event("ADDON_LOADED","FindAnUpgrade")
    assert(N.Core.ready and N.App:IsReady() and SlashCmdList==registry and registry.PVP==native)
    assert(SLASH_FINDANUPGRADE_SND_FINDANUPGRADE1=="/findanupgrade" and SLASH_FINDANUPGRADE_SND_FAU1=="/fau")
    local messages=#W.messages
    registry.FINDANUPGRADE_SND_FINDANUPGRADE("status");registry.FINDANUPGRADE_SND_FAU("status")
    assert(#W.messages==messages+2)
    W.Event("PLAYER_LOGOUT")
    assert(SlashCmdList==registry and registry.PVP==native)
    assert(not registry.FINDANUPGRADE_SND_FINDANUPGRADE and not registry.FINDANUPGRADE_SND_FAU)
    assert(not SLASH_FINDANUPGRADE_SND_FINDANUPGRADE1 and not SLASH_FINDANUPGRADE_SND_FAU1)
end)

-- An expected registration failure must not abort initialization or steal a command.
test("SND slash collisions retain the other owner and still initialize the addon",function()
    local N=W.Reset();local other=function()end
    SLASH_OTHER1="/fau";SlashCmdList.OTHER=other
    W.Event("ADDON_LOADED","FindAnUpgrade")
    assert(N.Core.ready and N.Core.hooked and SlashCmdList.OTHER==other)
    assert(SlashCmdList.FINDANUPGRADE_SND_FINDANUPGRADE and not SlashCmdList.FINDANUPGRADE_SND_FAU)
    assert(N.App.log:Entries()[1].level=="Warn")
    SLASH_OTHER1=nil;SlashCmdList.OTHER=nil
end)

-- A command can already be in chat's dispatch table without a SLASH_* alias.
test("SND respects an imported chat command while keeping the other alias usable",function()
    local N=W.Reset();local other=function()end
    local previous=hash_SlashCmdList
    hash_SlashCmdList={["/FAU"]=other}
    W.Event("ADDON_LOADED","FindAnUpgrade")
    assert(N.Core.ready and not SlashCmdList.FINDANUPGRADE_SND_FAU and not SLASH_FINDANUPGRADE_SND_FAU1)
    local messages=#W.messages
    SlashCmdList.FINDANUPGRADE_SND_FINDANUPGRADE("status")
    assert(#W.messages==messages+1)
    W.Event("PLAYER_LOGOUT")
    assert(hash_SlashCmdList["/FAU"]==other)
    hash_SlashCmdList=previous
end)

-- A failed multi-hook attach must leave no live partial subscriber and retry once.
test("SND quest hooks recover atomically and stop after logout",function()
    local N=W.Reset();local nativeHook=hooksecurefunc
    hooksecurefunc=function(target,method,callback)
        if target==_G and method=="QuestInfo_Display" then error("renderer temporarily unavailable") end
        return nativeHook(target,method,callback)
    end
    W.Event("ADDON_LOADED","FindAnUpgrade")
    assert(not N.Core.hooked and N.App.log:Entries()[1].level=="Warn")
    local offers=0;N.Core.Offer=function() offers=offers+1 end
    QuestFrameDetailPanel:Fire("OnShow");assert(offers==0,"partial attachment is inert")
    hooksecurefunc=nativeHook;W.Event("PLAYER_REGEN_ENABLED")
    assert(N.Core.hooked and #QuestFrameDetailPanel.hooks.OnShow==1,"retry reuses the native dispatcher")
    offers=0;QuestFrameDetailPanel:Fire("OnShow");assert(offers==2,"native renderer and additive script each deliver once")
    W.Event("PLAYER_LOGOUT");QuestFrameDetailPanel:Fire("OnShow")
    assert(offers==2 and not N.App:IsReady() and not SlashCmdList.FINDANUPGRADE_SND_FINDANUPGRADE)
end)

local api=ROOT .. "/.work/blizzard/Interface/AddOns/Blizzard_UIPanels_Game/Mainline/QuestFrame.lua"
local file=io.open(api,"rb")
if file then file:close()
    test("actual pinned Forever detail renderer and material setter integrate", function()
        W.Reset(); assert(loadfile(api))()
        QuestFrameDetailPanel.scripts.OnShow = QuestFrameDetailPanel_OnShow
        for _,key in ipairs({"QuestFrameRewardPanel","QuestFrameProgressPanel","QuestFrameGreetingPanel","QuestFrameDeclineButton","QuestFrameCloseButton","QuestFrameAcceptButton"}) do _G[key]=W.Object() end
        QuestGetAutoAccept=function() return false end; InputUtil={IsGamepadUIEnabled=function() return false end}
        GetQuestBackgroundMaterial=function() return nil end; GetQuestPortraitGiver=function() return 0 end; QuestFrame_HideQuestPortrait=function() end
        QuestDetailScrollFrame={ScrollBar={ScrollToBegin=function() end}}; QuestInfo_HideAlphaDependentText=function() end; GetCVar=function() return "1" end
        -- Blizzard itself owns these protected visibility calls. Other scenarios
        -- keep the strict native mutation guard active for addon callbacks.
        for _,key in ipairs({"MaterialTopLeft","MaterialTopRight","MaterialBotLeft","MaterialBotRight"}) do QuestFrameDetailPanel[key].native=false end
        W.Event("ADDON_LOADED","FindAnUpgrade"); W.Offer(92124); assert(tinted() and QuestFrameDetailPanel.Bg.atlas=="QuestBG-Parchment")
        W.Offer(783); assert(normal()); assert(QuestFrameDetailPanel.fadingProgress==1024)
    end)
else
    print("SKIP actual pinned Forever detail renderer and material setter integrate: pinned fixture absent")
end
