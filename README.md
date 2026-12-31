# dice-roller
Dice, scene cards, status, entrances and character cards for a Vampire: The Masquerade V5 chronicle. Unofficial fan work under the Dark Pack agreement; see CREDITS.md.

Load a file from jsDelivr, at a fixed commit: `https://cdn.jsdelivr.net/gh/dnalegri/dice-roller@COMMIT/cards.js`. Every function draws into `mount`, or the element with id `vtm`.

| File | Functions |
| --- | --- |
| cards.js | `VTMTitle(menu)`, `VTMScene(scene)`, `VTMStatus(status)`, `VTMEntrance(people)`, `VTMCards({you, cast, create})`, `VTMDaysleep(day)` |
| roller.js | `VTMCheck(CHECK, STATE)`: 3D dice with three.js, or drawn on a plain canvas if that can't load |
| beast.js | `VTMBeast(DATA, STATE)`: a scene whose words turn into the Beast's, with the frenzy test. Loads roller.js itself |
| scenes.js | `VTMDoc(doc)`, `VTMMail(mail)` |

`cards-test.html` shows every card with sample data (`#scene/bar`, `#title`, `#small`, `#full`, `#hurt`, `#entrance`, `#cards`, `#create`) and is the easiest place to see the fields.

**Pictures.** `look` on a scene or title names a painting in `art/scenes`; LOOKS.md lists all of them. The `vegas_` ones are a still painting with two layers of light (`_a`, `_b`) that glow over it. Their sources are in tools/vegas. `clan` gives a character that clan's symbol; `clan` also takes `camarilla`, `anarch`, `sabbat` or `inquisition`, for someone whose faction is known but not the clan. `pic` names a portrait in `art/faces` instead. `VTMArt` lists every name.

**Entrances.** `tone` is how the player's character sees them right now: `ally` (the court's seal and corners), `threat` (a ring of blood that drips), `unknown` (half in the dark), or left out (a thin plain ring). It is never a hint about the truth. Someone with no name and no clan is `unknown` by itself.

**Status.** With no `change` it shows everything. With a `change` it shows one line, unless Hunger reaches 4, there is aggravated damage, or half the Health is gone. At Hunger 5 the blood spills across the card.

**Characters.** `you` gets the full sheet, sections closed unless `create` is set. `cast` shows only `tie`, `know` and `seen`: what the player's character knows. Picking a portrait sends `[Portrait] Name: woman_waves (what she looks like).`; keep the first word for `pic`; picking a clan sends `[Clan] Name: Lasombra.`

**Daysleep.** Each dream can have its own `look`. It stays black and white until it's picked. Sending lets the dawn fade into it.

Tests: serve the folder and open test.html.
