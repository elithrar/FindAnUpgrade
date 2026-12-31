# Changelog

## 0.1.37

Dependency update: updated lupa to 2.9, ruff to 0.17.8, uv to 0.14.0.

## 0.1.36

- Update SomethingNeedDoing to 0.6.2 to avoid conflicts with slash commands already registered in chat.
- Refresh the Python build tools and GitHub Actions used to check and package the addon.

## 0.1.35

- Record 23 quests observed in Forever build 71139, including 19 Riverglades quests.
- Record 16 item rewards across eight quests, including the guaranteed Warding Candle and two reward choices for In Memoriam.
- Keep unobserved rewards and current quest availability unconfirmed.

## 0.1.34

- Record 27 quests observed in Forever build 71139, including 22 Riverglades quests.
- Record 12 item rewards across seven quests. A Taste of Home lists a guaranteed item and two choices. Apple of My Eye and Goes Down Smooth each list a stack of five.
- Keep unobserved reward groups and current quest availability unconfirmed.

## 0.1.33

- Record six quests observed in Forever build 71139, including Field Marshal's Log, Learning to Ride and Safety Checks.
- Record the guaranteed rewards for Key Ingredients and Upstream Contamination. Upstream Contamination lists three Superior Healing Potions.
- Keep unobserved rewards and current quest availability unconfirmed.

## 0.1.32

- Record 33 quests observed in Forever build 71037, including Riverglades quests and the Desolace variant of Lost Shipping Crate.
- Record 12 direct item rewards across six quests. Findings for the Explorer's League and Twice Misplaced Trust each list a guaranteed item and a choice group. Gaseous Gold lists five Riverglades Marsh Gas.
- Keep unobserved reward groups and current quest availability unconfirmed.

## 0.1.31

- Record Plans: Orcish War Leggings as a guaranteed reward from The Old Ways (2756).
- Correct the recorded minimum level for six quests. The Battle of Alterac, The Battle for Alterac, Hero of the Stormpike and Hero of the Frostwolf now list 58. Control Four Bases now lists 50, and With Wind Beneath Your Wings lists the recorded template minimum of 100.
- Record titles and levels for nine existing quest IDs and categories for six quests. Cached template records do not establish current quest availability.

## 0.1.30

- Record 22 quests observed in Forever build 71037, including quests in Riverglades and The Drowned City.
- Add 14 direct reward items across eight quests. Keep choose-one alternatives and exact quantities, including five Undermine Clam Chowder from WANTED: Trapclaw.
- Keep unobserved rewards and current quest availability unconfirmed.

## 0.1.29

- Record Noise Complaints (97405), level 44/minimum 38, with Mauler's Mutton, Ogre Bone and Souvenir Ogre Tooth as choose-one rewards.
- Record its Stranglethorn Vale category while keeping guaranteed rewards, current availability, starter and map location unconfirmed.

## 0.1.28

- Fix addon initialization when the client declines duplicate registration of the addon-loaded event. Bundle SomethingNeedDoing 0.5.4.

## 0.1.27

- Bundle SomethingNeedDoing 0.5.3 with stricter native event registration checks and settings/layout lifecycle fixes.
- Retain FindAnUpgrade's existing settings, gameplay data and UI owners; this dependency update does not migrate saved data or change quest facts.

## 0.1.26

- Correct Take Four Bases (8121) to its recorded minimum level of 50; its quest level remains 60.

## 0.1.25

- Correct Operation: Death to Angerforge to offer Conqueror's Medallion or Conqueror's Pendant, and The Darkreaver Menace to offer Skyfury Helm or Skyfury Gauntlets. Keep unobserved guaranteed rewards unknown.
- Record cached titles and levels for the remaining two Brawl at the Maul item-started quests and Green With Envy, preserving unconfirmed availability and unknown rewards.
- Record Remember That I Love You under Duskwood while preserving its original classification and starter coordinates.
- Preserve original source receipts, reward quantities, restrictions and recorded costs. Item stats continue to come from the native client.

## 0.1.24

- Add Noggle's Razorblade as a guaranteed reward from Noggle's Lost Satchel, retaining the two elixir choices and their quantities.
- Correct additional recorded guaranteed and choice groups from exact native quest observations, including Facing Negolash and Lethtendris's Web.
- Record verified quest titles and levels, including Challenger of the Gods and Brawl at the Maul, while keeping unconfirmed quests and rewards dependent on native proof.
- Preserve original source receipts, supplementary rewards, starter links, restrictions and recorded costs. Item stats and use details remain supplied by the native client.

## 0.1.23

- Use Blizzard’s chain-link icon and native expand/collapse textures for Quest chain, replacing unsupported font glyphs.

## 0.1.22

- Expand Quest chain into compact nested rows inside the finder, showing earlier quests, the selected quest and follow-ups with levels and completion status.
- Find follow-ups from recorded prerequisites, preserve branching paths and shared requirements, and distinguish replacement and alternative quests from progression steps.
- Inspect chain rewards and save individual steps without changing search filters; keep the disclosure next to its rows and quest IDs in hover/context actions.

## 0.1.21

- Correct quest starter attribution: distinguish supplied items and turn-in NPCs from verified quest starters, preserving the original source evidence.
- Reconcile supported reward items, quantities and guaranteed/choice groups with exact native-client observations published by the Quests site.
- Keep unobserved reward groups and current availability uncertain; preserve independently recorded rewards that may come from scripts.
- Label published base money, XP and reputation consistently in the finder, while retaining current native reward values when available.

## 0.1.20

- Record the verified link from Ve'han's Research Notes to quest 93521.
- Keep the quest title, levels, requirements, rewards and current availability unconfirmed; require native proof before treating it as an offer.
- Preserve prior receipts and quest records. Item icons, stats, cooldowns and companion details continue to come from the native client.

## 0.1.19

- Record the verified starter links from Razza's Heart, Skarr's Broken Gauntlet and Mushgog's Crown of Thorns to their exact quest IDs.
- Keep all three quest titles, levels, requirements, rewards and current availability unconfirmed; item names and item stats do not become quest facts.
- Require native proof before these identities can appear as quest offers, and retain unknown rewards until native data is ready.
- Preserve original receipts and reject conflicting starter or primary evidence during refreshes.

## 0.1.18

- Add Lard's Lunch Slicer, Forest Troll Leggings and Jewel of the Guard Captain to their verified reward groups.
- Correct The Last Element (7201) and Dark Vessels choice sets while keeping guaranteed rewards unknown and preserving other same-title variants.
- Record Find Bingles under Loch Modan while retaining its Ironforge giver coordinates and original classification.
- Apply five exact cached metadata corrections, including both WANTED titles; preserve unconfirmed identities and reward uncertainty.
- Retain Fetch 'n' Fletch as an unconfirmed cached identity with unknown rewards and a native-proof requirement.

## 0.1.17

- Add both separately cataloged Gettin' Buzzed quests with their guaranteed rifle, recipe and five potions; keep unobserved choices and current availability unknown.
- Add two guaranteed rewards and one choice to Saving Sharpbeak, plus new choices for Set Them Ablaze! and A Little Help From My Friends.
- Correct The Captain's Chest (614) to its recorded choices while retaining its hidden-trigger status and unknown guaranteed rewards.
- Correct Delivery to Magatha Grimtotem and The Great Ezra Grimm quest titles from exact cached observations.
- Preserve original receipts, quantities, costs and restrictions; item stats continue to come from the native client.

## 0.1.16

- Add six verified reward choices across Trol'kalar, The Brood of Onyxia, Dark Heart and WANTED: Overseer Maltorius.
- Correct 12 separately cataloged choice sets, adding 18 verified choices while retaining existing rewards and leaving unobserved guaranteed rewards unknown.
- Apply 11 exact cached quest metadata corrections, retaining unconfirmed NYI quests and unknown availability.
- Preserve original source receipts, reward quantities and costs; item stats continue to come from the native client.

## 0.1.15

- Fix slash-command registration taint that could block Blizzard's `/pvp` command with an `ADDON_ACTION_FORBIDDEN` error.
- Update the bundled SomethingNeedDoing runtime to 0.5.2 and preserve Blizzard's command registry during startup and cleanup.

## 0.1.14

- Add five verified reward choices across Rescue OOX-17/TN!, Malin's Request, Rescue OOX-09/HL! and Gordunni Cobalt.
- Apply 19 exact cached quest metadata updates, including Deliver the First Shipment; keep recovered unconfirmed quests and unknown rewards unconfirmed.
- Use separately recorded categories for Stout to Kadrell (Loch Modan) and The Ancient Hilt (Zephras Isle), preserving primary status labels and existing giver coordinates.
- Retain original source receipts and reject conflicting metadata/category refreshes.

## 0.1.13

- Rank usable one-handed quest rewards against an equipped two-handed weapon, while retaining equipment and uniqueness checks.

## 0.1.12

- Add Goblin Switchblade, Mystic Heavy Armor Kit and Stromgarde Cuffs to their verified quest reward groups.
- Apply 49 exact quest name and level corrections from the published build 70790 cached catalog, including 14 outside the chart. Preserve unknown availability and unresolved reward groups.
- Name item 282315 Ancient Hilt while preserving its guaranteed association with The Ancient Hilt. Item stats continue to come from the native client.
- Retain original source receipts and per-record cached payload hashes; reject conflicting quest-title refreshes.

## 0.1.11

- Sync verified November 4–6 Quests updates: five new reward items, exact reward choices, eight quest level corrections, and The Ancient Hilt with its unnamed guaranteed item.
- Mark quests completed on turn-in and hide completed quests by default in Quests and Shortlist; turn off Hide completed quests in Options to inspect them again.
- Replace the selected tab underline with a gentle gold glow.

## 0.1.10

- Explicitly enable mouse input on custom options controls, including close/action buttons, checkboxes, fields and sliders.
- Update the bundled SomethingNeedDoing runtime to 0.4.3 for shared options input and aligned color swatches.

## 0.1.9

- Share options control styling with SomethingNeedDoing 0.4.2: consistent dropdowns, checkboxes, numeric fields, sliders and scrollbars.
- Preserve the two-column settings layout, native menus, existing saved settings and recovery after interrupted panel construction.

## 0.1.8

- Sync the October 29 Quest website corrections: add Weevil K. Neevil to My Little Friends, resolve three placeholder reward names, and correct three minimum levels to 35.
- Keep both Sign Me Up! item reward lists unconfirmed instead of claiming they are empty.
- Retain the original source snapshot and hash-bound website update evidence; reject conflicting future imports.

## 0.1.7

- Update the bundled SomethingNeedDoing runtime to 0.4.0; retain existing settings and UI ownership.

## 0.1.6

- Use SomethingNeedDoing 0.3.0 for core events, hooks and slash commands; preserve existing settings and gameplay behavior.

## 0.1.5

- Refresh saved quest titles and levels in Shortlist after player-level changes or metadata invalidation, using the same metadata cache as Quests.

## 0.1.4

- Publish only the current release's notes while preserving and verifying changelog history.
- Allow reviewed release tooling to validate and publish an unchanged older tag, with the same exact-source, archive, tag and upload checks.

## 0.1.3

- Leave keyboard movement available when opening or reopening `/fau`, including after typing in search.
- Use Blizzard's subtle clear-search icon in both Quests and Shortlist. Clearing refreshes results and releases keyboard focus.

## 0.1.2

- Add optional, passive quest-data recording with bounded separate storage, privacy filtering, manual JSON export and clear/pause controls in Options. Recording remains off until enabled.
- Add strict repository-local submission validation and read-only catalog comparison. Native observations remain review evidence; they do not replace published catalog facts.

## 0.1.1

- Keep the quest inspector to the right of the cursor when space permits, using vertical clearance around the game tooltip before switching sides. The inspector stays anchored while moving into reward icons.

- Align quest-card reward and warning footers with the card's left inset.

- Clarify the quest inspector position setting and document patch-version and release-tag requirements for contributors.
