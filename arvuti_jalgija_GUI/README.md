# Arvuti kasutaja jälgija

Python-programm, mis mõõdab hiire ja klaviatuuri tegevuse põhjal arvuti aktiivset kasutusaega, salvestab päevade kaupa statistikat ning võrdleb kasutusaega kasutaja seatud päevase eesmärgiga. Programmil on eestikeelne graafiline kasutajaliides (GUI) ja käsureaversioon (CLI).

## Paigaldus

1. Paigalda Python 3, kui see ei ole veel paigaldatud.
2. Laadi projekt GitHubist alla või klooni repositoorium:

   ```bash
   git clone https://github.com/MarijaGorbunova0/Arvuti_jalgija.git
   cd Arvuti_jalgija/arvuti_jalgija_GUI
   ```

3. Ava terminal kaustas `arvuti_jalgija_GUI` ja paigalda vajalikud teegid:

   ```bash
   python -m pip install -r requirements.txt
   ```

   Kasutatavad teegid on `pynput`, `pandas` ja `matplotlib`. Graafiline kasutajaliides kasutab ka Tkinterit, mis on tavaliselt Windowsi Pythoni paigaldusega kaasas. Tkinteri kontrollimiseks käivita `python -m tkinter`.

   Ubuntu puhul võib olla vaja paigaldada Tkinter eraldi:

   ```bash
   sudo apt install python3-tk
   ```

   Kui sinu süsteemis on Pythoni käsk `python3`, kasuta seda edaspidi käsu `python` asemel. Hiire ja klaviatuuri jälgimiseks on vaja sobivat graafilist töölauakeskkonda ning vastavaid ligipääsuõigusi.

## Kasutamine

### Graafiline kasutajaliides (GUI)

Käivita programmi kaustas:

```bash
python gui.py
```

1. Esimesel käivitamisel küsib programm päevast eesmärki tundides (nt `2` või `1,5`). Kui jätad selle määramata, kasutatakse vaikimisi kahe tunni eesmärki.
2. Vajuta **Alusta jälgimist**, et alustada aktiivse kasutusaja mõõtmist.
3. Vajuta **Peata**, kui soovid jälgimise lõpetada. Jälgimise saab hiljem uuesti käivitada.
4. Vajuta **Muuda eesmärki**, et määrata uus päevane eesmärk (1 minut kuni 24 tundi).
5. Vajuta **Salvesta graafik**, et salvestada mõlemad graafikud faili `graafik.png`.

### Käsureaversioon (CLI)

Käsureaversioon on endiselt kasutatav samas kaustas.

| Käsk | Tegevus |
| --- | --- |
| `python arvuti_jalgija.py` | Käivitab jälgimise. Esimesel korral küsib päevast eesmärki. |
| `python arvuti_jalgija.py statistika` | Kuvab viimase 7 päeva kasutusaja, summa, keskmise ja eesmärki ületanud päevade arvu. |
| `python arvuti_jalgija.py graafik` | Kuvab päeva- ja nädalagraafiku ning salvestab need faili `graafik.png`. Vajab eelnevalt kogutud andmeid. |
| `python arvuti_jalgija.py eesmark` | Muudab päevast eesmärki. |

Käsureal jälgimise lõpetamiseks vajuta **Ctrl+C**.

**NB!** Ära käivita graafilist ja käsurea jälgimist samaaegselt, sest mõlemad kasutavad samu andme- ja seadistusfaile.

## Tehtud

### Aktiivse kasutusaja mõõtmine ja andmed

- Jälgitakse hiire liigutamist, klõpse, kerimist ja klahvivajutusi. Vajutatud klahvide sisu ei salvestata.
- Aktiivset kasutusaega loetakse sekundites. Kui viimasest tegevusest on möödunud üle 60 sekundi, ei lisata enam aktiivset aega enne uut tegevust.
- Aeg salvestatakse kuupäevade kaupa CSV-faili.
- Jälgimise ajal salvestatakse andmed ligikaudu iga 30 sekundi järel ning jälgimise peatamisel või GUI-akna sulgemisel.
- Päevast eesmärki saab määrata ja muuta; see salvestatakse JSON-faili.

### Graafiline kasutajaliides

- **Reaalajas taimer:** tänase päeva aktiivne kasutusaeg kuvatakse kujul HH:MM:SS ja kasutajaliidest uuendatakse ligikaudu kord sekundis.
- **Jälgimise olek:** kuvatakse, kas jälgimine on peatatud, programm ootab uut tegevust või kasutaja on aktiivne.
- **Juhtnupud:** jälgimist saab alustada ja peatada ning päevast eesmärki muuta ilma programmi sulgemata.
- **Eesmärgi jälgimine:** kuvatakse päevane eesmärk, selle täitmise protsent ja edenemisriba.
- **Teavitus:** päevase eesmärgi saavutamisel kuvatakse jälgimise ajal hüpikaken ja antakse helisignaal. Eesmärgi saavutamine ei peata jälgimist automaatselt.
- **Statistika:** kuvatakse viimase seitsme päeva kasutusaja summa ja keskmine kasutusaeg päevas.
- **Päevagraafik:** viimase 7 päeva aktiivne kasutusaeg tundides.
- **Nädalagraafik:** käesoleva ja kolme eelneva kalendrinädala kasutusaeg tundides (esmaspäevast pühapäevani).
- **Eesmärgijoon ja värvid:** graafikutel näitab katkendjoon praegust eesmärki; eesmärki ületanud tulbad on punakad ja ülejäänud sinised. Nädala eesmärk võrdub päevase eesmärgi seitsmekordse väärtusega.
- **Graafikute eksport:** mõlemad graafikud saab GUI kaudu PNG-pildina salvestada.

## Failid

| Fail | Kirjeldus |
| --- | --- |
| `gui.py` | Tkinteril põhinev graafiline kasutajaliides. |
| `arvuti_jalgija.py` | Programmi põhiloogika ja käsureaversioon: jälgimine, andmete lugemine ja salvestamine, eesmärgid ning statistika. |
| `requirements.txt` | Vajalikud Pythoni teegid. |
| `README.md` | Projekti dokumentatsioon ja kasutusjuhend. |
| `kasutus.csv` | Tekib automaatselt andmete salvestamisel; sisaldab kuupäevi ja aktiivseid sekundeid. |
| `seaded.json` | Tekib eesmärgi salvestamisel; sisaldab päevast eesmärki minutites. |
| `graafik.png` | Tekib graafiku salvestamisel GUI või käsurea kaudu. |

Andme-, seadistus- ja graafikufailid salvestatakse programmi kausta.

## Plaanis

- Programmi automaatne käivitumine koos operatsioonisüsteemiga.
- Tänase hüpikakna asemel või kõrval süsteemne töölauateavitus.
