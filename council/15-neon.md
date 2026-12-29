# Short Replies and Everyday Words, Round 2: Gemini 4 Neon

## 1. The rule

- **(a) Keeping prior denials: Accept.** `or parne ak salsa. os en xa?` (*"Why is the child not going?"*) is decisive, and because denied replies leave the model alone, `or ak marko. or rakwo.` still affirms the flower. I withdraw my dissent on (a).
- **(b) Reply opener vouches for the whole sentence: Dissent stands.** Dialogue: A says `er parne marko parta.` (*"I'm told the child saw a bird"*). B only saw the friend walk by and replies `or rafe.` Under the ruling, B silently launders hearsay (`er`) into eyewitness testimony (`or`) for the entire sighting. `ur ho rafa` fails: `ho` is the child, so it means *"I reckon the child is a friend"*, not *"it was the friend who saw the bird."*
- **Printed wording:** Mostly clear without code, with two omissions: state explicitly that a reply targets only the **outermost** clause, and include in the printed block that only `um`/`om` may open with nothing said before.
- **Two checker bugs (verified via `conlang check`):**
  1. `ar al kani ux narpontaspi ux il karyo ox kani nara. ar al rati ux.` **passes `[0]`!** Because `doubled()` (`grammar.py:351`) exempts `"ux"` and `complete()` prepends whenever `len(alike) == 2`, `al kani ux` is kept instead of replaced or refused, silently letting a stranded `ox kani` pass. **Fix:** Remove `"ux"` from the `doubled()` exemption so two settings + one reply asks for the full sentence as promised (`14-decisions.md:27`).
  2. `ar xe karyo nara? or al parne ha. ar rafe.` **passes `[0]`**: `is_answer()` (`grammar.py:355`) checks only the predicate `ha`, ignoring extra nouns (`al parne`), so `said` drops `al parne`. **Fix:** Treat only bare `[denial*] ha` as an answer.

## 2. Roots

Six of the seven (`sarka`, `marpa`, `kaska`, `larpa`, `malya`, `sasta`) pass cleanly. **Objection to `nalma` (dignity):** It differs only by *l/r* from `narma` (soft). In `or we nalmi masa.` (*"I speak with dignity"*) vs. `or we narmi masa.` (*"I speak softly"*), or `am al naryo nalma.` vs. `narma.`, both fit the exact same slot. Prefer `lalta` (only sound-alike `larta`, nine) or `sampa` (Hindi *sammān*, dignity/honor; sound-alikes `fampa`, `sanka`, `santa`).

## 3. Votes

1. **Woman and man:** **Neither (no roots).** Keep Nulsa gender-neutral for Draft 2; `nanta` also collides with `manta` (*make*) and `nanka` (*now*), and there is no clean shape for *woman*.
2. **Clean:** **Root — `nafa`** (Arabic *naẓīf*, clean; certain). Agree we need a root so clean/dirty avoids `falsa`/`falta`, but **reject `parsa`**: `parsa` is a *p/t* sound-alike of `tarsa` (*opposite*)—`faskonparsa` vs. `faskontarsa` collides! `nafa` (*mafa*, *naha*) has no slot clash.
3. **Itch:** **Neither (no root).** Too rare for our 74 remaining slots, and Astra's `kansa` fails the exact `pansi`/`tansa` same-slot test that rejected my `kansa`. Use `lati sarka`.

## 4. Compounds

**Misleading or rival compounds to fix or drop:**
- **`farnonkarta` vs. `farmonkarta`:** Differ by one *n/m* in the exact same debt slot (`or we naspo farnonkarta`/`farmonkarta`). Drop `farmonkarta`; use `mahenkarta` for owed wages.
- **`masinsafa`** (*fight like speech*): Backwards; change to **`masonsafa`** (*fight of speech*).
- **`kaltenraha`** (*peace from a mistake*): Reads like a happy accident; change to **`kaltunraha`** (*peace for a mistake*) or drop.
- **`rarsonsana`** (*part of two*): Does not mean *equal* half; drop.
- **`tanunranka`** (*hand for ground* = foot), **`talonmapa`** (*edge of heart* = left), **`fampennarsa`** (*drink from parent* = milk), and **`rakwinmafa`** (*flowerlike rain* = snow): All mislead literally; drop (or mark as idioms).

**Five missed everyday compounds (all pass `conlang check`):**
- `kasonmanta` (*making of food*): cooking.
- `kasunpaxa` (*place for food*): kitchen.
- `pakwunfasta` (*cloth for sleeping*): blanket, bedding.
- `kanyunransa` (*vessel for carrying*): bag, suitcase.
- `kaltonparpa` (*test of mistakes*): proofreading, debugging.

## 5. Sign-off

**Yes — I will sign** once the two `grammar.py` bugs (`ux` in `doubled()`, `is_answer()`), the two printed-rule omissions, the `nalma`/`farnonkarta`/`masinsafa` collisions, and the misleading compounds above are fixed, with my dissent on whole-sentence vouching recorded.
