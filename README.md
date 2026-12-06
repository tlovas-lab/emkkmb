# emkkmb – ÉMK KMB tájékoztató és tanácsadó felület

Statikus webhely (HTML + CSS + kevés JavaScript), build lépés nélkül. Cél-cím: https://emkkmb.vercel.app

## Szerkezet

```
index.html                  Kezdőlap
tajekoztatok/               Tájékoztatók (MI az oktatásban, Képzésfelülvizsgálat 2026)
tanacsadas/                 Tanácsadó eszközök (hub)
tanacsadas/hallgatoi/       Hallgatói haladás- és tanácsadó (önálló alkalmazás)
kepzok-kepzese/             Képzők képzése program
felmeresek/                 Anonim felmérések és eredmények
bizottsag/                  A Bizottság
assets/site.css             Közös arculat (BME bordó)
vercel.json                 Tiszta URL-ek, biztonsági fejlécek, noindex a tesztidőszakra
_src/build.py               A közös fejlécű oldalak generátora (nem kerül ki a webre)
```

A `tanacsadas/hallgatoi/index.html` kézzel szerkesztett, önálló oldal; a többi oldalt a `_src/build.py` állítja elő:
`python3 _src/build.py`

## Telepítés Vercelre (első alkalom)

1. GitHub-fiók → új repository: `emkkmb` (lehet privát). A mappa teljes tartalmát töltsd fel (a GitHub webfelületén „Add file → Upload files”, húzd be a mappát).
2. vercel.com → „Sign up / Log in with GitHub”.
3. „Add New… → Project” → válaszd az `emkkmb` repót → Import.
4. Beállítások: Framework Preset = **Other**, Build Command = üres, Output Directory = üres (gyökér). → **Deploy**.
5. A projekt neve legyen `emkkmb` – ekkor a cím `emkkmb.vercel.app` (ha a név szabad; ha foglalt, a Settings → Domains alatt adható másik `*.vercel.app` név).

Ezután minden GitHubra feltöltött módosítás automatikusan új verziót telepít.

Alternatíva Git nélkül: Node.js telepítése után a mappában `npx vercel` (előnézet), majd `npx vercel --prod`.

## Élesítés előtt

- `vercel.json`-ban és a fejlécben a `noindex` a tesztidőszakra szól: élesítéskor töröld, ha a keresők indexelhetik az oldalt.
- A `<!-- TODO -->` jelölésű helyeken (tagok, kapcsolat, infografika PDF, alkalmak) a tartalmat ki kell tölteni.
- Hosszabb távon érdemes kari aldomaint kérni (pl. kmb.epito.bme.hu) – ez a Vercelben „Custom domain”-ként, egy CNAME-rekorddal köthető be.
