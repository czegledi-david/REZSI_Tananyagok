# A) Piramisok – weboldal kódolása

A feladat egy rövid bemutató weboldal a piramisokról: a szöveg a `forras.txt` állományban van, a képek és a félkész stíluslap (`piramis.css`) adottak. A szöveget HTML-elemekkel kell felépíteni, majd a stíluslapot öt ponton kiegészíteni.

!!! info "Előkészítés"
    - Töltsd le és bontsd ki a [forrásfájlokat](adatok/agazati_2025_forrasok.zip). A `piramis.html`-t **ugyanebbe a mappába** mentsd, ahol a képek és a `piramis.css` vannak – így elég a fájlneveket megadni az útvonalakban.
    - A feladatlap: [agazati_2025_feladatlap.pdf](adatok/agazati_2025_feladatlap.pdf)
    - Kapcsolódó tananyag: [HTML – Szövegformázás, listák és attribútumok](../../HTML/2.00.md), [Hivatkozások](../../HTML/3.00.md), [Képek](../../HTML/4.00.md)

!!! tip "Munkamódszer"
    Először másold be a `forras.txt` **teljes** szövegét a keretbe, és csak utána alakítsd ki egymás után a címeket, bekezdéseket, listákat. Így nem marad ki egyetlen mondat sem. Menet közben gyakran nézd meg az oldalt a böngészőben (++f5++).

## 1–3. Az oldal váza

A feladat: `piramis.html` fájl, magyar nyelv, UTF-8 kódolás, „Piramisok” cím a böngésző címsorában, hivatkozás a `piramis.css` stíluslapra.

??? success "Megoldás"
    ```html
    <!DOCTYPE html>
    <html lang="hu">
    <head>
        <meta charset="UTF-8">
        <title>Piramisok</title>
        <link rel="stylesheet" href="piramis.css">
    </head>
    <body>

    </body>
    </html>
    ```

    - A nyelvet a `<html>` elem `lang` attribútuma, a kódolást a `<meta charset>` adja meg.
    - A `<title>` a böngésző **címsorában (fülén)** jelenik meg, nem az oldalon.
    - A stíluslapot a fejrészben, `<link rel="stylesheet">` elemmel csatoljuk.

## 4. A keret és a szöveg

A feladat: egy DIV keret a `leiras` azonosítóval, benne a `forras.txt` teljes tartalma.

??? success "Megoldás"
    ```html
    <!-- részlet -->
    <body>
        <div id="leiras">
            ... ide kerül a forras.txt szövege ...
        </div>
    </body>
    ```

    A stíluslapban a `#leiras` kijelölő vonatkozik erre a keretre: az `id` értéke elé `#` kerül, az osztályé elé `.`.

## 5–6. Címek és bekezdések

A feladat: a „Piramisok” 1-es, a „Története”, „Érdekességek” és „Vörös piramis” 2-es szintű címsor; a bekezdések a **minta szerint**.

??? success "Megoldás"
    ```html
    <!-- részlet -->
    <h1>Piramisok</h1>

    <p>A gízai piramis a legrégebbi és egyben az egyedüli fennmaradt építmény az ókori világ hét csodája közül.</p>

    <h2>Története</h2>

    <p>A görög elnevezés után ...</p>
    ```

!!! warning "A bekezdések a mintát követik, nem a forrásfájlt!"
    A `forras.txt` és a minta bekezdésekre bontása **eltér**. A „Története” rész a forrásban három bekezdés, a mintán négy:

    1. „A görög elnevezés után …” – „… ideje is bizonytalan.”
    2. „Elképesztően pontos munkát …” – „… a magassága pedig 146 méter.”
    3. „Nem maradt fent semmilyen írásos emlék …” – „… míg másokat ott helyben bányásztak.”
    4. „Sok kőre volt szükség …” – „… több mint ötmillió tonna!”

    Az „Érdekességek” rész a forrásban három bekezdés, a mintán kettő: az első „… szemet gyönyörködtető látványt.” mondattal ér véget, a második az „Erre a célra fehér mészkövet …” mondattal kezdődik.

## 7–8. A képkeretek

A feladat: az első bekezdés után és az utolsó címsor előtt egy-egy `kepkeret` osztályú DIV, benne a kép, utána a kapcsos zárójelek közötti képaláírás (a `{ }` jelek nélkül). Ha az egeret a kép fölé visszük, vagy a kép nem jeleníthető meg, a „Gizai piramis”, illetve a „Vörös piramis” szöveg jelenjen meg.

??? success "Megoldás"
    ```html
    <!-- részlet -->
    <div class="kepkeret">
        <img src="piramis.jpg" alt="Gizai piramis" title="Gizai piramis">
        A piramis egy négyzet alapú gúla alakú építmény.
    </div>
    ```

    ```html
    <!-- részlet -->
    <div class="kepkeret">
        <img src="voros.jpg" alt="Vörös piramis" title="Vörös piramis">
        Vörös, ugyanis vörös mészkőből építették, bevésések szerint mintegy 17 éven át.
    </div>

    <h2>Vörös piramis</h2>
    ```

    A feladat **két** dolgot kér, ezért **két** attribútum kell:

    | Attribútum | Mikor jelenik meg? |
    | :--- | :--- |
    | `alt` | ha a kép **nem jeleníthető meg** (és ezt olvassa fel a képernyőolvasó) |
    | `title` | ha az egeret a kép **fölé visszük** (buboréksúgó) |

    A szöveget pontosan úgy írd, ahogy a feladat kéri: „Gizai piramis” (így, ékezet nélkül).

!!! tip "Miért kerül a keret a lista elé?"
    A `.kepkeret` jobbra úszik (`float: right`), ezért az utána következő lista és szöveg a bal oldalán folyik körbe. Ha a keretet a lista **után** tennéd, a kép a lista alá kerülne – a mintán viszont mellette van.

## 9. A hivatkozás

A feladat: a „Mezopotámiai lépcsős minta” kifejezésből új ablakban megnyíló hivatkozás, a `[ ]` jelek közötti URL-lel; a `[ ]` jeleket törölni kell.

A forrásban így szerepel:

```text
Az első piramisok még a Mezopotámiai lépcsős[https://hu.wikipedia.org/wiki/Zikkurat] minta alapján épültek
```

??? success "Megoldás"
    ```html
    <!-- részlet -->
    Az első piramisok még a <a href="https://hu.wikipedia.org/wiki/Zikkurat" target="_blank">Mezopotámiai lépcsős minta</a> alapján épültek
    ```

    - A hivatkozás szövege a teljes kifejezés („Mezopotámiai lépcsős minta”) – az URL a szöveg **közepén** állt, ezt ki kell emelni onnan.
    - Az új ablakot (lapot) a `target="_blank"` attribútum adja.

## 10. A felsorolások

A feladat: a `+` jellel kezdődő bekezdésekből mindkét helyen számozatlan felsorolás, a `+` jelek nélkül.

??? success "Megoldás"
    ```html
    <!-- részlet -->
    <ul>
        <li>A piramis szó valószínűleg a gúla magasságára vonatkozó óegyiptomi geometriai terminusból, a peremusz szóból ered. Ezt társították hozzá később a görög pür tűz szóhoz.</li>
        <li>Az egyiptomiak mer-nek nevezték, ennek a szónak a jelentése „a fölemelkedés helye”.</li>
        <li>Kr. e. 2580 és 2530 közt kezdték a munkálatokat, de az, hogy mennyi időt igényelt a lenyűgöző méretű építmény elkészítése, az nem ismert.</li>
    </ul>
    ```

    Számozatlan felsorolás: `<ul>`, számozott: `<ol>`; a listaelemek mindkettőben `<li>`.

## A teljes HTML-fájl

??? success "piramis.html"
    ```html
    <!DOCTYPE html>
    <html lang="hu">
    <head>
        <meta charset="UTF-8">
        <title>Piramisok</title>
        <link rel="stylesheet" href="piramis.css">
    </head>
    <body>
        <div id="leiras">
            <h1>Piramisok</h1>

            <p>A gízai piramis a legrégebbi és egyben az egyedüli fennmaradt építmény az ókori világ hét csodája közül.</p>

            <div class="kepkeret">
                <img src="piramis.jpg" alt="Gizai piramis" title="Gizai piramis">
                A piramis egy négyzet alapú gúla alakú építmény.
            </div>

            <ul>
                <li>A piramis szó valószínűleg a gúla magasságára vonatkozó óegyiptomi geometriai terminusból, a peremusz szóból ered. Ezt társították hozzá később a görög pür tűz szóhoz.</li>
                <li>Az egyiptomiak mer-nek nevezték, ennek a szónak a jelentése „a fölemelkedés helye”.</li>
                <li>Kr. e. 2580 és 2530 közt kezdték a munkálatokat, de az, hogy mennyi időt igényelt a lenyűgöző méretű építmény elkészítése, az nem ismert.</li>
            </ul>

            <h2>Története</h2>

            <p>A görög elnevezés után leginkább Kheopsz piramisaként ismerik, ókori neve Ahet Hufu, azaz Hufu fényhegye volt. Hufu az óbirodalom egyik fáraója volt, Kr. e. 2590 és 2540 közt kezdte uralkodását, mely valószínűleg 23 évig tartott, bár Hérodotosz 50 évet említ. Ahogy a regnálásának dátuma, úgy a piramis építésének ideje is bizonytalan.</p>

            <p>Elképesztően pontos munkát végeztek az 4500 évvel ezelőtti kőművesek tízezrei. A piramis oldalai csak néhány centiméternyit térnek el egymástól, mindegyik nagyjából 230 méter. Az alap szinte tökéletesen vízszintes, a magassága pedig 146 méter.</p>

            <p>Nem maradt fent semmilyen írásos emlék a tervezéséről és az építésről, így a tájolásáról is csak elméleteink vannak. Az bizonyos, hogy korabeli csillagászati módszerekkel választották ki a fekvését. Ezek után kezdték meg az egy köbméteres, két tonnás, szabályosra faragott kövekből az összerakást. Az alapanyagok egy részét távolabbról hozták a helyszínre, míg másokat ott helyben bányásztak.</p>

            <p>Sok kőre volt szükség, míg összejött a mintegy 2,5 millió darab. Az így elkészült, újkorában valószínűleg hófehér gúla össztömege több mint ötmillió tonna!</p>

            <h2>Érdekességek</h2>

            <p>Egyiptom nem hiába a piramisok hazája, a hivatalos adatok alapján 130 piramis létezéséről tudunk. Az első piramisok még a <a href="https://hu.wikipedia.org/wiki/Zikkurat" target="_blank">Mezopotámiai lépcsős minta</a> alapján épültek, de később, az Óbirodalomban elterjedtek a ma is ismert gúla alakúak. A felépült kőtömböket valamivel muszáj volt díszíteni, mivel önmagukban nem nyújtottak túlságosan szemet gyönyörködtető látványt.</p>

            <p>Erre a célra fehér mészkövet használtak, ami az ókor óta eltelt x évszázadot nem feltétlenül élte túl. A piramisokat szabad emberek építették, nem rabszolgák. (Rabszolgák csak a házakban voltak, és gyerekekkel foglalkoztak elsősorban) Azt viszont mai napig nem tudjuk, hogy ezért járt-e fizetség, valószínű, hogy az embereket kötelezően befogták egy bizonyos időre, amit az építéssel kellett tölteniük.</p>

            <div class="kepkeret">
                <img src="voros.jpg" alt="Vörös piramis" title="Vörös piramis">
                Vörös, ugyanis vörös mészkőből építették, bevésések szerint mintegy 17 éven át.
            </div>

            <h2>Vörös piramis</h2>

            <ul>
                <li>Sznofru fáraó Vörös piramisa az első olyan próbálkozás a világon, mely során sikeresen megalkottak egy „valódi”, sima oldalú piramist.</li>
                <li>A 104 méterével ez a negyedik legmagasabb a valaha épített, egyiptomi piramisok közül.</li>
                <li>Manapság, ami a Vörös piramist igazán különlegessé teszi, az tulajdonképpen a kevés ember, ugyanis a gízai fennsíkhoz képest, itt sosincs túl nagy tömeg.</li>
            </ul>
        </div>
    </body>
    </html>
    ```

## 11. A stíluslap kiegészítése

A beállításokat a stíluslap **meglévő** kijelölőinél kell elvégezni – nem kell új szabályt írni, és a HTML-be sem kerülhet `style` attribútum.

| | Feladat | Hová? | Mit? |
| :--: | :--- | :--- | :--- |
| a) | a `hatter.jpg` legyen az oldal háttere | `body` | `background-image: url('hatter.jpg');` |
| b) | a `leiras` elem belső margója 35 képpont | `#leiras` | `padding: 35px;` |
| c) | az `h1` stílusa vonatkozzon az `h2`-re is | `h1` | a kijelölő: `h1, h2` |
| d) | a `kepkeret` elem szegélye 2 képpont, folytonos, dimgray; a szöveg dőlt | `.kepkeret` | `border: 2px solid dimgray;`<br>`font-style: italic;` |
| e) | a hivatkozások szövege félkövér | `a` | `font-weight: bold;` |

!!! tip "Belső és külső margó"
    A **belső margó** (*padding*) a tartalom és a szegély közötti távolság, a **külső margó** (*margin*) a szegélyen kívüli. A b) feladat a belsőt kéri.

??? success "piramis.css – a kiegészített stíluslap"
    A módosított sorok mellett megjegyzés áll.

    ```css
    body {
        font-family: sans-serif;
        background-image: url('hatter.jpg');        /* a) */
    }

    #leiras {
        background-image: url('keret.png');
        width: 880px;
        margin: auto;
        margin-top: 50px;
        margin-bottom: 50px;
        border-top-left-radius: 50px;
        border-bottom-right-radius: 50px;
        padding: 35px;                              /* b) */
    }

    h1, h2 {                                        /* c) */
        color: grey;
        font-variant: small-caps;
        text-shadow: 1px 1px rgb(195, 180, 180);
    }

    p {
        text-indent: 35px;
        text-align: justify;
        letter-spacing: -0.1px;
        line-height: 150%;
    }

    .kepkeret {
        width: 375px;
        float: right;
        text-align: center;
        font-size: 75%;
        padding: 0px 5px 5px;
        margin-left: 10px;
        background-image: url('keret.png');
        border-radius: 25px;
        overflow: hidden;
        box-shadow: 10px 10px 10px yellow;
        border: 2px solid dimgray;                  /* d) */
        font-style: italic;                         /* d) */
    }

    .kepkeret img {
        width: 385px;
        position: relative;
        left: -5px;
    }

    a {
        text-decoration: none;
        font-weight: bold;                          /* e) */
    }

    ul {
        line-height: 1.5;
        margin-bottom: 25px;
    }
    ```

## Az eredmény

??? success "A kész oldal a böngészőben"
    ![A kész weboldal](adatok/megoldas_weboldal.jpg)

    A sortörések böngészőnként és ablakmérettől függően kissé eltérhetnek a mintától (például hogy a „Története” cím a kép mellé vagy alá kerül) – ez nem hiba.

## Ellenőrzőlista beadás előtt

- [ ] A fájl neve `piramis.html`, és a képekkel, a `piramis.css`-sel egy mappában van.
- [ ] A szövegből egyetlen `{ }`, `[ ]` és `+` jel sem maradt.
- [ ] Mindkét képnek van `alt` és `title` attribútuma, a kért szöveggel.
- [ ] A hivatkozás új lapon nyílik meg.
- [ ] A bekezdések a **mintát** követik.
- [ ] A HTML-ben nincs `style` attribútum; minden formázás a `piramis.css`-ben van.
- [ ] Az oldal hibátlan a [W3C validátorban](https://validator.w3.org/#validate_by_upload).
