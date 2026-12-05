# 8. klassi väikeklassi matemaatika tunnimaterjalide koostaja

Avalik hoidla sisaldab korduskasutatava ChatGPT oskuse juhiseid ning olemasolevaid DOCX-näidiseid. Oskuse nimi on **8. klassi väikeklassi matemaatika tunnimaterjalide koostaja**.

## Tutvustus

**Matemaatika abi** on ChatGPT-s rakendatav oskus ehk korduvkasutatav juhiste ja töövoo komplekt, mis suunab ChatGPT-d ja aitab III kooliastme matemaatikaõpetajal koostada eeskätt 8. klassi väikeklassi ja HEV-õpilaste jaoks selgeid ning jõukohaseid õppematerjale. See toetab ühe uue matemaatilise teadmise või oskuse õpetamist korraga ning aitab luua teema selgitamiseks ja harjutamiseks vajalikke töölehti. Materjalid on üles ehitatud nummerdatud sammudena, mis aitavad hoida tunnitegevuse rahuliku ja järjepidevana ning täiendavad õpilase õpimappi. Kui varem õpitud lahendusvõte või valem ununeb, saab õpilane õpetaja suunamisel pöörduda tagasi vastava sammu juurde.

Õpetaja annab sammu kohta numbri, pealkirja ja kirjelduse. Agent küsib puuduva teabe lihtsate küsimustega, üks korraga. Valemid, näited ja ülesande näidispilt on valikulised: õpetaja võib need lisada või paluda agendil ülesanded ise koostada. Õpetaja juhib teema sisu ja otsustab, kas lisada materjalikomplekti teine samm.

### Näidisprompt

Vestluse alustamiseks sobib järgmine viip:

```text
Loe läbi [README](https://github.com/helenapaal-creator/matemaatika-vaikeklassile/blob/main/README.md) ja seal viidatud oskuse juhised. Rakenda neid selles vestluses.

**Tahan tunnimaterjale luua.**
```


## Jaga teise ChatGPT kasutajaga

Jaga seda README aadressi:

https://github.com/helenapaal-creator/matemaatika-vaikeklassile/blob/main/README.md

Lisa see juhis:

> Loe läbi README, seejärel ava ja loe oskuse SKILL.md, kõik viidatud juhendfailid ning templates-kaustas olevad DOCX-näidised. Rakenda neid selles vestluses oskusena „8. klassi väikeklassi matemaatika tunnimaterjalide koostaja”. Küsi puuduvaid andmeid ühe küsimuse kaupa ning jäta juba vastatud küsimused vahele. Enne materjalide tegemist kontrolli, kas vajalikud PNG/JPG-näidised on vestluses lisatud.

ChatGPT saab juhiseid rakendada selles vestluses, kui ta pääseb avalikele GitHubi failidele ligi. See ei paigalda oskust püsivalt kasutaja kontole. Kui ChatGPT faile ei ava, laadi need GitHubist alla ja lisa vestlusse.

## Kuidas sisendit anda

Õpetaja ei pea prompti Wordis ette valmistama ega väljundfailide nimesid ette kirjutama. Kui oskus on selles vestluses juba aktiveeritud või selle juhised on vestlusesse toodud, piisab alustuseks lausest: **„Tahan tunnimaterjale luua.”** Tavalises uues vestluses kasuta enne ülaltoodud näidisprompti, mis palub ChatGPT-l README ja viidatud oskuse juhised läbi lugeda.

Kui sammude andmeid pole veel antud, küsib oskus ühe küsimuse korraga järgmises järjekorras:
1. Mis on sammunumber?
2. Mis on sammu pealkiri?
3. Mida õpilane selle sammu järel oskab?
4. Kas on valemeid või näiteid, mida kindlasti kasutada? Kui pole, võib õpetaja öelda „pole, koosta ise”.
5. Kas õpetaja lisab ülesande näidispildi, või koostab oskus ülesanded kirjelduse põhjal?

Pilt on valikuline. PNG/JPG-faili võib vastava küsimuse peale otse vestlusse lohistada. Pildita variandi jaoks piisab vastusest: **„Pilte pole, koosta ise.”** Kui samm on sisestatud, küsib oskus, kas lisada järgmine samm. Ühes materjalikomplektis on üks või kaks sammu.

Õpetaja võib soovi korral kõik sammud ja andmed ka kohe ühes sõnumis kirjutada. Siis jätab oskus juba antud küsimused vahele ja küsib ainult puuduva info.

Näiteks:
> Koosta materjalid.  
> 43 — Võrrandi põhiomadused: võrrandi pooli võib vahetada; mõlemale poolele võib liita või lahutada sama avaldise; mõlemat poolt võib korrutada või jagada sama nullist erineva arvuga.  
> 44 — Kahe tundmatuga võrrandist muutuja avaldamine: jäta valitud muutuja vasakule poolele ja vii teised liikmed paremale.

## Väljundid ühe sammu kohta

Iga õpisamm kirjeldab sammunumbri, pealkirja ja oskuse, mida õpilane harjutab. Vajaduse korral lisanduvad valemid või näited; ülesannete näidispildi võib õpetaja lisada soovi korral. Ühe sammu kohta loob oskus kolm Wordi faili:

| Fail | Sisu |
|---|---|
| `VAJA_TEADA_samm_nr_X.docx` | Ühepoolne A4 teoorialeht. Sellel on sammu number ja pealkiri, õpitava oskuse kirjeldus ning asjakohased valemid ja juhised. |
| `Harjutusülesanded_samm_X.docx` | Õpilase kahepoolne A4 harjutusleht ülesannetega, mis lähtuvad sammu kirjeldusest ja liiguvad lihtsamast keerukamani. Ülesannete arv ei ole ette määratud. |
| `Harjutusülesanded_samm_X_VASTUSTEGA.docx` | Õpetaja variant samade ülesannete, järjestuse ja paigutusega. Vastused ning lahendused on sinisega. |

Kahe sammu korral luuakse üks teoorialeht mõlema sammu kohta ning kummagi sammu jaoks õpilase harjutusleht ja vastustega õpetajaleht – kokku viis faili. Slaidid ei kuulu väljundisse.

## Oskuse ja juhendfailid

- [Oskuse põhijuhis](skills/8kl-vaikeklassile/SKILL.md)
- [Töövoog ja sisend](skills/8kl-vaikeklassile/references/toovoog.md)
- [Mallide ja kvaliteedikontrolli nõuded](skills/8kl-vaikeklassile/references/mallid-ja-kvaliteedikontroll.md)
- [DOCX-näidised](templates/README.md)

## Kasutatavad failid

Hoidlas olevad dokumendid on olemasolevate tööde **kujundus- ja struktuurinäidised**, mitte tühjad vormid. Oskus peab tegema neist koopiad ning muutma ainult uut tundi puudutavat sisu; allikfaile ei kirjutata üle.

- [Teoorialehe näidis, sammud 37 ja 38](templates/VAJA_TEADA_sammud_nr_37_ja_38.docx)
- [Õpilase harjutuslehe näidis, samm 37](templates/Harjutusülesanded_samm_37.docx)
- [Vastustega õpetajalehe näidis, samm 37](templates/Harjutusülesanded_samm_37_VASTUSTEGA.docx)

Sammu X ja Y PNG/JPG-pildid lisatakse soovi korral konkreetse ülesande sisendina. Slaidid ei kuulu selle oskuse väljundite hulka.

## Sisend õpetajalt

Iga sammu kohta anna sammunumber, sammu nimi ja kirjeldus; valem lisa, kui see on asjakohane. Soovi korral lisa X.PNG ja Y.PNG ülesannete sisu ning struktuuri näidetena. Kui kohustuslik teave puudub, küsib oskus ainult selle puuduva teabe.

## Tulemuste sarnasus

Oskus kirjeldab soovitud töövoogu, kuid ei taga teises ChatGPT kontos algse agendiga identseid vastuseid. Tulemused sõltuvad ka sellest, kas vestluses on DOCX-näidised ja ülesandepildid avatud ning kas kasutaja ChatGPT võimaldab DOCX-failide loomist.
