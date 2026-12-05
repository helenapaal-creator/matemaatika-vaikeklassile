# 8. klassi väikeklassi matemaatikaoskuse kasutamine ChatGPT-s

See hoidla sisaldab korduvkasutatavat ChatGPT oskust õpetajale, kes valmistab ette 8. klassi väikeklassi rutiinse matemaatikatunni materjale.

## Mida oskus teeb

Õpetaja annab iga uue matemaatikaoskuse kohta sammunumbri, pealkirja ja selgituse. Oskus koostab tavaliselt viis Wordi faili:

1. ühe A4 teoorialehe mõlema sammu kohta;
2. esimese sammu kahepoolse ülesannetelehe ja siniste vastustega õpetajavariandi;
3. teise sammu kahepoolse ülesannetelehe ja siniste vastustega õpetajavariandi.

Igal ülesannetelehel on 16 ülesannet ühes veerus. Kui õpetaja lisab JPG-näidise, lähtub oskus sellest; muul juhul loob sobiva raskusastmega ülesanded ise. Teoorialeht jätab iga sammu juurde ruumi õpetaja 3–4 näite jaoks.

## ChatGPT-le antav link ja käsk

Jaga seda README aadressi:

https://github.com/helenapaal-creator/matemaatika-vaikeklassile/blob/main/README.md

Palu teisel ChatGPT-l:

> Loe läbi see README. Ava ja loe loetletud SKILL.md ning kõik seal viidatud juhend- ja näidisfailid. Kasuta neid selles vestluses oskusena „8. klassi väikeklassi matemaatikaoskuse õpetaja abimees”. Kui sa ei saa mõnd faili avada, ütle täpselt, millist faili on vaja lisada.

Oskuse põhijuhis asub failis [SKILL.md](skills/8kl-vaikeklassile/SKILL.md). Täiendavad pedagoogilised ja vormistusjuhised ning sisendi näidis on allpool. ChatGPT võib avaliku hoidla faile lugeda ainult siis, kui tal on selles vestluses veebilehtede või GitHubi sisu avamise võimalus. README link aitab tal failid üles leida, kuid ei paigalda oskust püsivalt. Püsivaks kasutuseks lisa oskus ChatGPT oskuste jaotisesse, kui see võimalus on sinu kontol saadaval.

## Oskuse failid

| Fail | Sisu |
|---|---|
| [SKILL.md](skills/8kl-vaikeklassile/SKILL.md) | Oskuse käivitamise tingimused, vestlusvoog ja põhikäitumine |
| [Pedagoogika ja väljundi nõuded](skills/8kl-vaikeklassile/references/pedagoogika-ja-valjundi-nouded.md) | Õppija toetamine, materjalide sisu ja vormistus |
| [Töövoog ja failinimed](skills/8kl-vaikeklassile/references/toovoog-ja-failinimed.md) | Viie faili loomise reeglid ja nimetamine |
| [Sisendi näidis](examples/sample_input.json) | Näidis ühe sammu ja 16 ülesandega |
| [Wordi loomise skript](scripts/generate_materials.py) | Valikulise Python-skripti abil saab sisendandmetest luua DOCX-failid |
| [Python sõltuvused](requirements.txt) | Skripti DOCX-i loomise sõltuvus |

Raw-failide URL-ide baas on:

https://raw.githubusercontent.com/helenapaal-creator/matemaatika-vaikeklassile/main/

Näiteks SKILL.md:

https://raw.githubusercontent.com/helenapaal-creator/matemaatika-vaikeklassile/main/skills/8kl-vaikeklassile/SKILL.md

## Alustamiseks vajalik sisend

Palju õpetajal esitada:

- sammunumber;
- sammu pealkiri;
- lühike kirjeldus või vajalik reegel;
- vajadusel JPG-foto töövihikust, õpikust või varasemast näidisest;
- soovitud raskusaste või erisoov, kui see erineb tavalisest.

Kui sammunumber, pealkiri või sisu puudub, küsib oskus puuduva info enne ülesannete koostamist. Ära eelda ega mõtle välja õpiku sammunumbreid või reegleid.

## Valikuline failide genereerimise skript

Skript eeldab Pythonit ja paketti `python-docx`. See loob ühe või kahe sammu sisendist DOCX-failid. Tavalise kahe sammu korral on väljundis viis faili.

```bash
pip install -r requirements.txt
python scripts/generate_materials.py --input examples/sample_input.json --output-dir valjund
```

Skript kasutab näidisandmeid ainult vormingu demonstreerimiseks. Õpetaja tegelik sammuteema ja näidisülesanded tuleb asendada sobiva sisendiga.

## Tähtis kasutuspiir

See hoidla jagab oskuse juhiseid ja materjale. README või GitHubi aadressi saatmine ei tähenda, et oskus on teise inimese ChatGPT kontole paigaldatud. Kui ChatGPT ei saa hoidla faile vestluses avada, laadib kasutaja need alla ja lisab vestlusse või installib oskuse oma kontol, kui see võimalus on olemas.
