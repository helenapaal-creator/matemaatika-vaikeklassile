# 8. klassi väikeklassi matemaatika tunnimaterjalide koostaja

Avalik hoidla sisaldab korduskasutatava ChatGPT oskuse juhiseid ning olemasolevaid DOCX-näidiseid. Oskuse nimi on **8. klassi väikeklassi matemaatika tunnimaterjalide koostaja**.

## Jaga teise ChatGPT kasutajaga

Jaga seda README aadressi:

https://github.com/helenapaal-creator/matemaatika-vaikeklassile/blob/main/README.md

Lisa see juhis:

> Loe läbi README, seejärel ava ja loe oskuse SKILL.md, kõik viidatud juhendfailid ning templates-kaustas olevad DOCX-näidised. Rakenda neid selles vestluses oskusena „8. klassi väikeklassi matemaatika tunnimaterjalide koostaja”. Küsi ainult puuduvaid kohustuslikke sisendiandmeid. Enne materjalide tegemist kontrolli, kas vajalikud PNG/JPG-näidised ja PPTX-mall on vestluses lisatud.

ChatGPT saab juhiseid rakendada selles vestluses, kui ta pääseb avalikele GitHubi failidele ligi. See ei paigalda oskust püsivalt kasutaja kontole. Kui ChatGPT faile ei ava, laadi need GitHubist alla ja lisa vestlusse.

## Lihtne viis õpetajal alustada

Õpetaja ei pea prompti Wordis ette valmistama ega väljundfailide nimesid ette kirjutama. Vestluses piisab näiteks:

> Koosta materjalid.  
> 43 — Võrrandi põhiomadused: võrrandi pooli võib vahetada; mõlemale poolele võib liita või lahutada sama avaldise; mõlemat poolt võib korrutada või jagada sama nullist erineva arvuga.  
> 44 — Kahe tundmatuga võrrandist muutuja avaldamine: jäta valitud muutuja vasakule poolele ja vii teised liikmed paremale.

Pildid 43 ja 44 võib otse vestlusse lohistada või manusena lisada. Pildid on valikulised. Kui pilte pole, ütle lihtsalt: **„Pilte pole, koosta ülesanded ise.”** Oskus loob need sammu kirjelduse põhjal ega küsi pilti juurde, kui kirjeldusest piisab.

Kui õpetaja kirjutab ainult „Koosta materjalid sammudele 43 ja 44”, küsib oskus puuduva numbri, pealkirja või kirjelduse kohta lühidalt. Väljundfailide nimesid pole vaja ise sisestada.

## Mida oskus teeb

Oskus aitab 8. klassi matemaatika väikeklassi õpetajal luua eesti keeles HEV-õpilastele sobivaid tunnimaterjale. Korraga käsitletakse üht uut teadmist või oskust.

Kahe sammu X ja Y puhul on väljund kuus faili:

1. `VAJA_TEADA_sammud_nr_X_ja_Y.docx`
2. `Harjutusülesanded_samm_X.docx`
3. `Harjutusülesanded_samm_X_VASTUSTEGA.docx`
4. `Harjutusülesanded_samm_Y.docx`
5. `Harjutusülesanded_samm_Y_VASTUSTEGA.docx`
6. `Tunniteema_samm_X_ja_Y.pptx`

Ühe sammu korral tehakse üks teoorialeht, üks harjutusleht, vastustega õpetajaleht ja slaidid (`Tunniteema_samm_X.pptx`). Ülesannete arv ja jaotus järgivad lähtepilti ning malli; kindlat ülesannete arvu ei eeldata.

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

Sammu X ja Y PNG/JPG-pildid lisatakse tavaliselt konkreetse ülesande sisendina. **PPTX-malli ei ole praegu hoidlas**; slaidide kujunduse säilitamiseks tuleb see enne slaidide koostamist vestlusse lisada.

## Sisend õpetajalt

Iga sammu kohta anna sammunumber, sammu nimi ja kirjeldus; valem lisa, kui see on asjakohane. Soovi korral lisa X.PNG ja Y.PNG ülesannete sisu ning struktuuri näidetena. Kui kohustuslik teave puudub, küsib oskus ainult selle puuduva teabe.

## Tulemuste sarnasus

Oskus kirjeldab soovitud töövoogu, kuid ei taga teises ChatGPT kontos algse agendiga identseid vastuseid. Tulemused sõltuvad ka sellest, kas vestluses on mallid ja näidispildid avatud ning kas kasutaja ChatGPT võimaldab DOCX- ja PPTX-failide loomist.
