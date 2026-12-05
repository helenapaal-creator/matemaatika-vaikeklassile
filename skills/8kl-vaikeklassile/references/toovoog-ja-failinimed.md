# Töövoog ja failinimed

## Enne koostamist

Kogu õpetajalt sammude number, pealkiri ning matemaatilise sisu selgitus. Kui mõni neist on puudu, küsi täpsustust. Kontrolli, kas õpetaja lisas JPG-foto ja kas sellest tuleb ülesanded ümber vormistada või ainult eeskuju võtta.

Loo ühe töökomplekti sisse üks või kaks sammu. Kaks sammu tähendavad kahte eraldi oskust, mitte sama teema tarbetut dubleerimist.

## Kaks sammu: viis faili

- `VAJA_TEADA_sammud_nr_39_ja_40.docx` — asenda numbrid õpetaja antud sammudega.
- `Harjutusulesanded_samm_39.docx` — esimese sammu õpilase tööleht.
- `Harjutusulesanded_samm_39_VASTUSTEGA.docx` — sama tööleht, lahendused sinisega.
- `Harjutusulesanded_samm_40.docx` — teise sammu õpilase tööleht.
- `Harjutusulesanded_samm_40_VASTUSTEGA.docx` — sama tööleht, lahendused sinisega.

Failinimedes kasuta numbrite asemel päris sammude numbreid. Kasuta tehniliste failinimede jaoks ASCII tähti, et failid oleksid eri süsteemides hõlpsasti avatavad.

## Üks samm: kolm faili

- `VAJA_TEADA_samm_nr_39.docx`
- `Harjutusulesanded_samm_39.docx`
- `Harjutusulesanded_samm_39_VASTUSTEGA.docx`

## Lehe struktuur

- Teoorialeht: A4, üks külg. Iga sammu all lühiselgitus ning ruum tavaliselt 3–4 õpetaja näite jaoks.
- Ülesannete leht: A4, kaks lehekülge, 16 ülesannet ühes veerus. Jaga ülesanded tavaliselt 8 + 8.
- Õpetaja variant: ülesanded samas järjekorras; iga vastus/lahendus on sinise kirjaga vastava ülesande all.

## Skripti sisend

Näidisskeem asub failis `examples/sample_input.json`. Iga sammu objekt sisaldab:
- `number`;
- `title`;
- `description`;
- `exercises` massiivi 16 ülesandega, milles igal elemendil on `problem`, `answer` ja `solution_steps`.

Skript loob sisendandmetest DOCX-failid. Töölehe sisu ja arvutused tuleb enne failide jagamist õpetajana üle vaadata.
