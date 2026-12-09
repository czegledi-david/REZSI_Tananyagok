# IT Oktatási Portál & Tananyagok

**Élő oldal: [tananyagok.czegledidavid.com](https://tananyagok.czegledidavid.com)**

Ez a repozitórium az informatikai, webfejlesztési és programozási kurzusaim tudásbázisa. Az oldal egy helyen gyűjti össze az elméleti jegyzeteket, a kódolási alapokat, a gyakorló feladatsorokat és a vizsgafelkészítő anyagokat.

## Kinek készült?

Az oldal **elsősorban a Remenyikes diákoknak** készült. A célja, hogy a tanórákon, szakkörökön és informatikai táborokban leadott anyagok, az órai vázlatok és a vizsgakövetelmények egyetlen, bárhonnan elérhető helyen legyenek.

A tudás mindenkié: ha nem vagy a diákcsoportok tagja, de érdekel a programozás, te is bátran használhatod az anyagokat önálló tanuláshoz.

## Mit találsz az oldalon?

- **Lépésről lépésre felépített elmélet:** az alapoktól a haladó algoritmusokig, érthető nyelven, példákkal.
- **Gyakorló feladatsorok:** a nagyobb fejezetek végén feladatok várnak, hogy rögtön ki is próbáld, amit megtanultál.
- **Másolható kódrészletek:** a példakódok egy kattintással a vágólapra tehetők.
- **Kiemelések és tippek:** a gyakori buktatókra és a jó programozói gyakorlatokra külön dobozok hívják fel a figyelmet.
- **Gyors keresés:** a **Ctrl+K** megnyitja a keresőt, amely alfejezet pontossággal mutatja meg, hol szerepel a keresett szó.
- **Sötét mód** és mobilon is jól olvasható felület.

---

## A motorháztető alatt

| Rész | Mivel készül |
|---|---|
| Tartalom | Markdown (`.md`) fájlok a `docs/` mappában |
| Weboldal-generátor | [Zensical](https://zensical.org) (a Material for MkDocs csapatának utódprojektje) |
| Beállítások | `mkdocs.yml` (a Zensical közvetlenül olvassa) |
| Menüsorrend | `docs/.nav.yml` |
| Build és élesítés | GitHub Actions (`.github/workflows/deploy.yml`) |
| Tárhely | Rackhost, a domain a Cloudflare-nél |

**Hogyan kerül fel egy változtatás az oldalra?** Minden `main` ágra pusholt commit után a GitHub Actions lebuildeli az oldalt, és FTPS-en feltölti a tárhelyre. Csak a megváltozott fájlok mennek fel, így egy új lecke pár percen belül élesben van. A futás állapota a repó **Actions** fülén követhető.

> Az oldal 2026 decemberéig Material for MkDocs-szal készült. Mivel annak támogatása 2027 májusában megszűnik, átállt a Zensicalra. A tartalom és a Markdown-szintaxis nem változott.

### Mappaszerkezet

```
REZSI_Tananyagok/
├── docs/                    ← minden tartalom itt van
│   ├── .nav.yml             ← a bal oldali menü sorrendje
│   ├── index.md             ← kezdőoldal
│   ├── C#/, Python/, ...    ← tananyagok témakörönként
│   ├── blog/posts/          ← Hírek és Közlemények bejegyzései
│   ├── images/, python_images/
│   └── files/               ← letölthető fájlok (PDF, feladatok)
├── deploy/.htaccess         ← szerverbeállítások (404 oldal, gyorsítótár)
├── .github/workflows/       ← automatikus build és feltöltés
├── mkdocs.yml               ← az oldal beállításai
└── requirements.txt         ← a szükséges Python-csomag (zensical)
```

---

## Lokális futtatás és szerkesztés

Ha a saját gépeden szeretnéd futtatni és szerkeszteni az oldalt (például jegyzetkészítőként), ezekkel a lépésekkel tudod beállítani a környezetet. Python 3.11 vagy újabb kell hozzá.

### 1. A repó letöltése

```bash
git clone https://github.com/czegledi-david/REZSI_Tananyagok
cd REZSI_Tananyagok
```

### 2. Virtuális környezet létrehozása és aktiválása

```bash
python -m venv venv
```

Aktiválás (a rendszerednek megfelelő sort válaszd):

```bash
source venv/Scripts/activate     # Windows, Git Bash
venv\Scripts\Activate.ps1        # Windows, PowerShell
source venv/bin/activate         # macOS / Linux
```

Ha sikerült, a parancssor elején megjelenik a `(venv)` felirat.

### 3. Függőségek telepítése

```bash
pip install -r requirements.txt
```

### 4. Az oldal indítása

```bash
zensical serve
```

Az oldal ezután a **http://localhost:8000** címen érhető el. Ha módosítasz és elmentesz egy `.md` fájlt, a böngésző magától frissül. Leállítás: **Ctrl+C**.

Legközelebb már csak a 2. lépés aktiválása és a `zensical serve` kell.

---

## Tartalom hozzáadása

### Új lecke

1. Hozd létre az `.md` fájlt a megfelelő témakör mappájában (pl. `docs/C#/5. Összetett Adatszerkezetek/5.07_ora.md`).
2. A fájl első sora legyen a lecke címe: `# 5.7. Lecke címe`. Ez jelenik meg a menüben is.
3. A képeket az `images/` (Python-anyagoknál a `python_images/`) mappába tedd, és relatív úttal hivatkozz rájuk.

### Új témakör (mappa)

Az új mappák maguktól megjelennek a menü végén. Ha máshova szeretnéd tenni, vedd fel a kívánt helyre a `docs/.nav.yml` listájában.

### Új hír

Hozz létre egy új fájlt a `docs/blog/posts/` mappában, a tetején a dátummal:

```markdown
---
date: 2026-12-09
---

# A hír címe

Rövid bevezető, ez látszik a hírlistában.

<!-- more -->

A hír folytatása.
```

### Hasznos Markdown-elemek

```markdown
!!! example "12. feladat"
    Feladatleírás doboz.

!!! tip "Tipp"
    Kiemelt tipp doboz.

!!! warning "Figyelem"
    Gyakori buktató.

??? success "Megoldás (kattints a megnyitáshoz)"
    Lenyitható doboz, például feladatmegoldásokhoz.

- [x] Kész feladat
- [ ] Még hátralévő feladat
```

---

## Közreműködés

Ha hibát találsz, vagy jegyzetkészítőként szeretnél tartalmat hozzáadni:

1. Készíts egy saját ágat (vagy ha nincs írási jogod, egy **fork**ot a repóról):
   ```bash
   git checkout -b python-fuggvenyek-javitas
   ```
2. Végezd el a módosítást, és ellenőrizd a `zensical serve`-vel, hogy jól jelenik-e meg.
3. Commitolj kis, jól elnevezett lépésekben (pl. `Python: 7.3 lecke elírásainak javítása`).
4. Pushold az ágat, és nyiss egy **Pull Requestet** a `main` felé. Átnézés után beolvasztom, és automatikusan élesedik.

> A `main` ágra kerülő minden változtatás azonnal kikerül az élő oldalra, ezért oda csak kipróbált tartalmat érdemes pusholni.

Az ötleteket és hibajelentéseket a repó **Issues** fülén is várom.

---

**Készítette:** Czeglédi Dávid · [czegledidavid.com](https://czegledidavid.com)
