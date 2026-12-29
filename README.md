# Kit Core

The shared parts of the kits for WoW Forever: the round kit button and the ring of slots around it, opening and closing, slots pinned so they stay out, secure flyouts (they open and their choices work in combat too), opening and closing the kit from its button in combat (floating kits, kits on a screen edge, kits shrunk on the pin, and from v36 kits in a tuck box), dragging, keeping the kit on screen, screen-edge layout, the settings panel, the minimap button, slash commands and key bindings (including the game's Quick Keybind Mode: every kit opens fully while it's up, so any slot, corner button or kit button can be bound by hovering it and pressing a key).

A kit hands Kit Core a description (its slots, what each one does, how it paints) and Kit Core runs the rest. [Kit Dock](https://github.com/Shukrat/KitDock) is optional: with it, a kit can join the gold pin and snap to screen edges (or, with `edgesOnly`, only the edges); without it, the kit stands on its own.

From v21 there's a reminder panel shared by every kit. Each kit has its own switch for it (Reminder panel in its settings), so some kits' reminders can be in the panel and others by their kit; drag it anywhere, and tick which of each kit's reminders go there. With a kit closed, those slots sit in the panel, full size, instead of beside the kit; open the kit and they're back in their places, glowing as usual. Closing a kit in combat puts them back in the panel too. Pinned buttons always stay by their kit. A kit can mark a slot `noPanel` (never in the panel) or set `panelDefault`.

From v23 a kit can let its buttons be dragged off it (`bars = true` in its description). In the kit's edit mode every button can be dragged: dropped away from the kit it floats there, always shown, and dropping more on it builds a bar (a row or a column, any length, any number of bars). Dropped on the kit, a button goes back to its place. A button on a bar is the slot itself, moved, so its drawer, corner button, glow and key binding come with it, and the kit closes up round the gap. With `zones`, the kit's own ring and row can be rearranged in edit mode too; the kit hears about it through `OnZones`. Bars and zone order are saved per character. Buttons on bars don't fade when idle and pinning doesn't apply to them.

From v24 the kit's settings window is easier to read and set. Each setting's description is its tooltip (beside the window) instead of a paragraph under it. Settings are grouped into cards, a group can start folded away (`S.Subheader(text, when, { fold = true })`), and up to four short choices show as a row of buttons instead of a menu. A search box in the window's header finds a setting by name or description across every page, and Key bindings is a link at the foot of the list. Kits can add `S.Note` (a line of grey words), `S.Choice` (a choice read and stored by functions), `S.Grid(2)` (checkboxes two to a line) and `S.Table` (a table of the kit's buttons, a row each with a tick box per column, and a name to click for the rest). A kit with `buttonTable = true` sets its buttons' pinning in its own table, on a page of its own (`FirstSettings` adds pages right after General), so Kit Core leaves out its "Pinned buttons" page. Fading is one choice (Never, When closed, When left open, Both) and General gathers fading and combat.

Also from v24, placing things is Kit Core's: one grid and one bar (grid size, Snap, Done) for the reminder panel and any piece a kit registers with `C.RegisterMover(key, { label, frame, test, can, done })`, dragged with `C.Place.Begin` / `C.Place.Stop` and switched with `C.Place.Update`. Pieces snap to the screen's middle lines, to each other and to the kit buttons, or else to the grid. **Move everything** (`C.MoveAll`: at the foot of the settings window's list, by Key bindings, or `move` after the slash command) puts every piece that's in use on the grid at once, and Done ends them all.

From v27 a row of choice buttons can carry column heads: `S.Choice(name, tip, list, get, set, fn, { heads = { "A", "B" } })` puts small gold words over each button, like a table's heads. Rows below it with the same choices line up under them, so only the first row needs heads. A choice can also have a tooltip of its own for its button: `{ value, label, tip, title }` in the list (title defaults to the label). And a kit can add lines under "Settings" at the foot of its right-click menu with `MenuAfterSettings(kit, root)`.

From v29 a colour setting can be a row of coloured squares: `S.Colors(name, tip, list, get, set, fn, opts)` with `list = { { value, label, { r, g, b } }, ... }` draws a square per preset, the one in use marked with a gold edge and an x, and with `opts.custom` (the value that means your own colour), `opts.getRGB()` and `opts.setRGB(r, g, b)` a Custom... button after them that shows your own colour in its square and opens the game's colour picker (Cancel puts back what you had). So a kit needs no separate Pick button or picker code of its own. In the game's own options list it's left out, like `S.Choice`.

From v30 a kit can put a frame of its own in the settings window, for what the other rows can't show (a preview, say): `S.Custom(name, tip, make)`. `make(parent, w)` builds the frame, `w` wide, and returns it with its height set; its `Paint()`, if it has one, runs each time the page is painted, and can change its height. The search box finds it by `name` and `tip`. It's the window's only: the game's options page skips it, so a kit can check `S.window` and give that page plain settings instead.

From v31 a zone can hold small buttons: `small = true` on a zone makes its slots small round buttons and the other zones' full slots, and a slot takes the size of whichever zone it's in, changing as it's dragged from one to another in edit mode (out of combat). Dragged off the kit onto a bar it's a full slot. `only = { slotKey, ... }` keeps a zone to the slots it lists (any other is offered the other zones, and one saved there goes back to the zone it started in). `track = true` on a ring zone puts its name just beyond its buttons, for a ring inside another ring. Warlock Kit's inner ring under the orb uses `small` and `track`: any of its buttons can go there, small, and full slots on the ring, under the line or on a bar.

From v35 edit mode shows where a dragged button will go. Each ring zone owns a band round the kit (`Kit:ZoneBands`): rings one inside another meet halfway between their radii, so the bands never overlap; the innermost starts just outside the kit's icon (a drop on the icon still puts a button back). A drop anywhere in a band, at any angle, goes on that ring (past either end of its buttons, on that end). The bands are shaded (the kit's `circle_mask` and `zone_ring` art), and the one a dragged button would land in lights up. The button under the mouse takes the size it would be there and says where it'll go (the zone's name, a bar, on its own, or back in its place), and a gold ring marks the spot it would take.

From v36 the bars go on the placing grid, the same one **Move everything** uses. Edit mode shows the grid under the kits, with Grid size and Snap on its bar (the same settings as when placing). A bar dragged by its box, or a button floating on its own, snaps to the screen's middle lines, the kit buttons and the other bars (a guide line shows what it lined up with), or else its left and top edges to the grid, and stays whole on the screen. Hold Shift to place it freely. The bars are also something the placed pieces (the reminder panel, a kit's timers and bars) line up with. Placing and editing a layout run together: **Move everything** also puts the kit it's pressed from into edit mode, so its buttons and bars move along with the timers and the panel. Edit mode's bar is the one bar at the top while both run, and its Done (or Esc) ends both.

From v33 the words Kit Core shows go through `KitCore.L`, keyed by their English, in the player's language: Simplified Chinese, and from v36 Traditional Chinese (Taiwan), with anything untranslated showing in English. A kit keeps its own words in its own table (Warlock Kit's `ns.L`, with `Locales\zhCN.lua` and `Locales\zhTW.lua`). Spell, item and zone names come from the game, not these tables. The zhTW block is made from the zhCN block above it by Warlock Kit's `tools/make_zhtw.py` (OpenCC plus a word list for the Taiwan client's terms): change the zhCN lines, then run that tool with this file linked at Warlock Kit's `Libs\KitCore`, rather than editing the zhTW lines by hand.

From v36 a kit in a Kit Dock tuck box opens and closes in combat too (it needs Kit Dock v29). It opens where it sits in the box, as it does out of combat. While it's open, the other kits in the box put their pinned buttons and reminders away, and the box's small kit icons and dividers hide; closing it brings them all back to their spots in the box's row. Opening a second kit from the box closes the first. The box can't slide out in a fight, so it stays as it was (tucked half off the screen, or out), and a kit in a box can't be dragged in combat. After combat the box is laid out as it would have been for the kit opening or closing. How it works: Kit Dock keeps where each kit's buttons go in the row (`D.BoxSpots`), which is the kit's closed layout for its secure snippet, and each kit's header carries two snippets the other kits in its box run on it (`kcboxquiet`, `kcboxback`).

From v40 every kit can close by itself: **Close the kit by itself** (General page, under Closing; off to start, unless the kit's own `defaults` set `autoClose` and `autoCloseAfter`) shuts the open kit a set time after the mouse last left it (Close after, 3 to 60 seconds, 10 to start). The count starts again whenever the mouse is on the kit, a slot or a button on a bar, or a drawer is open, so it never shuts while you're using it; editing the layout and Quick Keybind Mode keep it open. In combat it can't be closed by code, so it closes as the fight ends (unless the mouse is on it then). The settings are `autoClose` and `autoCloseAfter` in the kit's saved settings, the same names Warlock Kit used for its own, so Warlock Kit players keep what they had.

Also from v40, moved in from Warlock Kit so the other kits can have them:

- **Mute reminders in inns/cities** (`muteResting`, off to start), for a kit with `cfg.mute`: on its General page under Reminders, or wherever the kit puts it with `kit:MuteSetting(S)` when `cfg.mute = "own"`. While you're resting and it's on, Kit Core holds back the slots' pop-outs (`slot.Pop`; a slot with `noMute` still pops), and refreshes as you go in and out (`PLAYER_UPDATE_RESTING`). Not every glow is a reminder (a summon request glows in a city too), so the kit checks `kit:Muted()` for its own reminder glows.
- **Show the line** (`showLine`, on to start), on the Look page of a kit with a `divider`: off makes only the line's art see-through, so nothing round it moves, and it still shows while you edit the layout.
- `U.Quiet()`: true while you're dead, mounted or on a flight, when a reminder should hold off.

From v41 a closed kit's buttons in a tuck box keep their order in the box's row: the kit's edge columns in order, then its rim slots, then its extras, the same every time. Before, the order came out of a table keyed by frame, so a reminder coming or going (using an elixir in Consumables Manager, say) could shuffle the rest of the kit's buttons. A button that goes away still leaves the rest to close up after it, in the same order.

From v43 every kit remembers whether you left it open: open when you log out or reload, it opens again once you're in the world (as the fight ends, if you come in fighting, unless you open or close it yourself first). It's saved per character (`open` in the kit's character settings). Editing the layout and Quick Keybind Mode don't count: what's saved is how the kit was before you went into them.

From v44 a kit's page in Esc > Options > AddOns is a frame of its own instead of a row in the game's settings list. The game reuses those rows, and one that had shown a kit's button could block the Social page's Discord button (`ADDON_ACTION_FORBIDDEN` on `IsUserOAuthed`, blamed on the kit).

From v44, if a kit's own settings window can't be built, the kit says so in chat with the error itself: "Settings window failed to load (Warlock.lua:1234: ...). /wk help lists the slash commands." (the first line of the error, without the folders in front of the file name). The full error still goes to the game's error frame for BugSack and the like. Before v44 that error was only in the error frame, which nobody sees with script errors off, and chat said the settings panel wasn't available on this build, which was wrong.

From v44 a fight starting lets go of anything you're dragging (a kit button, a drawer's choice, a piece being placed), right where it is. The buttons are secure, so in combat an addon can't stop one moving: before this, a kit still held as a fight started stayed stuck to the mouse, under every click, until a reload. `C.FinishDrags()` does it, first thing on `PLAYER_REGEN_DISABLED`. A kit with a draggable secure frame of its own has to do the same.

From v45 a kit can put a page of its own in its settings window, with a list of its own over the sections (`cfg.optionsOwn`: the window's size, where its place is saved, and a `Build` that fills the page in). Consumables Manager's sets live there. A kit that doesn't set it gets the window exactly as before.

From v45 a kit can also do without its kit button (`cfg.noButton`): just its minimap icon (left-click settings, right-click the kit's menu, with a count on it), and the buttons it names on bars of their own (`cfg.ownBars`), moved as one piece each. Consumables Manager uses it. See "Without the kit button" in `KitCore.lua`.

From v46 a hover count gone wrong can't hold a kit open, or keep it from fading, for good. The count goes up on each OnEnter and down on each OnLeave, so an OnEnter with no OnLeave to match (a button running its own OnEnter again to refresh its tooltip, or a frame hidden or moved from under a still pointer) kept it above 0: Close the kit by itself worked after a reload and then never again, and Fade when left open stopped fading. Now, when the mouse leaves something with the count still above 0, and when either count runs out, Kit Core checks whether the pointer is really on anything of the kit's (`Kit:PointerOnKit`: its button, slots and their reminder-panel copies, the open drawer, and whatever was under the pointer when a hover was counted) and puts the count back to 0 if not (`Kit:HealHover`). A kit's own buttons should still refresh a tooltip without calling their OnEnter again.

From v48 `find` after the slash command (and **Lost the kit?** on the General page, `Kit:FindKit`) puts a kit in the middle of the screen from wherever it is: off the screen, on an edge, the pin or in a tuck box, on the minimap, or hidden. Only the kit's own spot changes: bars, pins and settings stay. It replaces `reset`, which still works but isn't listed any more; that one went to the kit's starting spot and left a hidden kit hidden.

From v47 a kit can sit on the minimap as an icon (`cfg.onMinimap`). Drag its button onto the minimap (or just outside it) and it snaps onto the ring; pull it well off and it's back on the screen where you let go. **Show as** on the General page does the same. It's the same secure button, only small, so it opens and closes in combat there too. Open, the kit is a tray beside the icon: the ring's buttons, the small ones (with the kit's own small frames first, `cfg.TrayExtras`), the line, and the row under it. Closed, nothing sits by the icon: reminders all go in the reminder panel, and buttons that stay out are on bars. In Edit layout, buttons drag out of the tray onto the screen or a bar, and back onto the tray (v47 and v48 let them be dragged out any time; from v49 it's Edit layout only); the tray closes up the gap. Shift-right-click a button sends it to the screen or back to the tray. Bars used there are a set of their own (`cdb.trayBars`, started from the kit's bars and pinned buttons), so going back to the screen finds the kit as it was. `cfg.MinimapShiftClick` gives the icon a shift-click.

A kit that can do without its kit button (`cfg.noButton`) switches the same way with `cfg.SetNoButton(kit, on)`, which stores the answer `noButton` gives: its button dropped on the minimap becomes its minimap icon, and the icon pulled well off the minimap is the button again, where it's let go. The clicks and the bars stay as they are for such a kit; there's no tray. People who had a kit before it could go on the minimap get one line in chat about it, once ever and once for all their kits (`C.MinimapNote`); nobody else does.

The class kits' shared parts (the range dot, and later the target bar, DoT bars, cooldown bar and proc timers) are in [Kit Class](https://github.com/Shukrat/KitClass), so First Aid, Camping and Fishing don't carry them.

Every kit ships its own copy of `KitCore.lua`; the newest copy loaded runs for every kit (see `VERSION` at the top of the file).

Used by: First Aid Kit, Camping Kit, Fishing Kit, Warlock Kit and Shaman Kit.

The minimap button is a LibDataBroker launcher shown by LibDBIcon (from v19), so square minimaps and minimap button-bag addons handle it like any other addon's button. The libraries are in `Libs/`, each under its own licence.

## How a kit uses it

Each kit's `.pkgmeta` pulls this repository into `Libs/KitCore` when a release is built, pinned to a tag:

```yaml
externals:
  Libs/KitCore:
    url: https://github.com/Shukrat/KitCore
    tag: v3
```

The kit's `.toc` loads `Libs\KitCore\Libs\Libs.xml` first (from v19: LibStub, CallbackHandler, LibDataBroker and LibDBIcon, for the minimap button), then `Libs\KitDock\KitDock.lua` (if it uses the dock), then `Libs\KitCore\KitCore.lua`, then its own file, which calls `KitCore.NewKit({ ... })` when it loads. The comment block above `C.NewKit` in `KitCore.lua` lists everything a kit can describe.

The kit ships the art Kit Core uses in its own `media` folder: `circle_mask`, `glow_ring`, `pin_dot`, `slot_border`, `ring_slot_*` and `ring_prof_*`, plus `zone_ring` for a kit that uses `zones` (v23).

A kit with `cfg.softSquare` (v47) also ships `soft_mask`, `soft_glow`, `soft_slot_*` and `soft_prof_*`, the same sizes as the round pieces they stand in for (Warlock Kit's `art/soft_square.py` makes them from the round ones). Its Look page then has a **Button shape** choice: round, or a soft square in the same gold rim (`db.shape`). The kit's own button stays round. `Kit:ShapeArt("circle_mask")` (or `glow_ring`, `ring_slot_`, `ring_prof_`) gives the art for the shape in use, for buttons a kit draws itself, and `cfg.OnShapes` runs when it changes. Squares need more room round a ring than circles do, so the layout spreads just enough that their corners don't meet (`Kit:SoftSpread`).

## ForeverImmersion

Each kit adds itself to the shared `ForeverUI.elements` list, so ForeverImmersion (and anything else that reads it) lists it as its own element, named after the kit. The frame it's given is `<prefix>Area` (e.g. `CampingKitArea`): an empty frame that follows the bounds of what the kit shows, for the mouseover reveal and the editor's box. Alpha set on it goes to the kit's holder, so the whole kit fades together. Kits show in every situation but Mount until the player changes it there.

## Releasing a new version

1. Raise `VERSION` in `KitCore.lua`.
2. Tag the commit `v<VERSION>` (e.g. `v3`) and push the tag.
3. The Bump kits workflow (`.github/workflows/bump-kits.yml`) opens a pull request in each kit moving its `.pkgmeta` to the new tag. Test each kit, then merge its PR. It needs a `KITS_TOKEN` secret (see the top of the workflow); a new kit goes in its list.

## Local development (Windows)

Clone this repository next to the kits (e.g. `C:\Users\Doug\Claude\KitCore`) and run `link-kits.bat` once. It links each kit's `Libs\KitCore` folder to this one with a directory junction, so an edit here shows up in every kit.

## License

All rights reserved, see `LICENSE`. Releases before this change were MIT and stay MIT.
