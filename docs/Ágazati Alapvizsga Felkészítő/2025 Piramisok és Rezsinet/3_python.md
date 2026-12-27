# B) Programozás Pythonban

Három, egymástól független program – mindegyiket **külön fájlba** kell menteni, a feladatban megadott néven. A `sajátnév` helyére a saját neved kerül, ékezet és szóköz nélkül, például `kovacsanna_paros.py`.

!!! info "Előkészítés"
    - Az `athaladasok.txt` a [forrásfájlok](adatok/agazati_2025_forrasok.zip) között van (külön is letölthető: [athaladasok.txt](adatok/athaladasok.txt)). A programmal **egy mappába** tedd.
    - Felkészülés a Python-részre: [Python – 19. Felkészülés az ágazati alapvizsgára](../../Python/19.md) (feladattípusok, gyakori hibák, mintafeladatsor)
    - Kapcsolódó tananyag: [10. évfolyam gyakorlat – Véletlenszám generálása](../../10.%20%C3%A9vfolyam/Programoz%C3%A1si%20alapok%20gyakorlat/09.md), [Lista létrehozása, feltöltése](../../10.%20%C3%A9vfolyam/Programoz%C3%A1si%20alapok%20gyakorlat/17.md), [Fájlkezelés: fájlba írás](../../10.%20%C3%A9vfolyam/Programoz%C3%A1si%20alapok%20gyakorlat/41.md), [beolvasás és feldolgozás](../../10.%20%C3%A9vfolyam/Programoz%C3%A1si%20alapok%20gyakorlat/42.md)

## 1. Páros vagy páratlan? (8 pont)

> Írjon programot, mely eldönti egy bekért egész számról, hogy páros-e vagy páratlan! A programot `sajátnév_paros` néven mentse el! Bekérés folyamán jelezze a felhasználó számára, hogy milyen adat bevitelét várja tőle a program!

??? success "Megoldás – `sajátnév_paros.py`"
    ```python
    szam = int(input("Kérek egy egész számot: "))

    if szam % 2 == 0:
        print(f"A(z) {szam} páros szám.")
    else:
        print(f"A(z) {szam} páratlan szám.")
    ```

    Két futtatás:

    ```text
    Kérek egy egész számot: 42
    A(z) 42 páros szám.
    ```

    ```text
    Kérek egy egész számot: -7
    A(z) -7 páratlan szám.
    ```

    - A „jelezze, milyen adatot vár” követelményt az `input()` **szöveges üzenete** teljesíti – üres `input()` esetén ez a pont elvész.
    - Egy szám akkor páros, ha 2-vel osztva a maradék 0 (`%`). Pythonban ez negatív számokra is helyesen működik.

## 2. Áthaladások a ReZsi bejáratánál (14 pont)

Az `athaladasok.txt` egy nap be- és kilépéseit tartalmazza; egy sor egy áthaladás, az adatok szóközzel elválasztva:

| # | Adat | Példa | Jelentés |
| :--: | :--- | :--- | :--- |
| 1 | irány | `1` | 1 = belépés, 2 = kilépés |
| 2 | azonosító | `10a1-21` | a diák kártyájának azonosítója |
| 3 | idő | `720` | 7 óra 20 perc |
| 4 | dátum | `2022-05-31` | |

```text
1 10a1-21 720 2022-05-31
1 10b8-21 720 2022-05-31
1 10a5-21 732 2022-05-31
…
```

> a) Olvassa be az `athaladasok.txt` állományt egy megfelelő adatszerkezetbe.<br>
> b) Írja ki a képernyőre a minta szerint, hogy ezen a napon hány áthaladás történt összesen a bejáratnál (ki- és belépéseket is beleszámítva).<br>
> c) Jelenítse meg a képernyőn az utolsó belépés adatait.

**Minta:**

```text
Az áthaladások száma ezen a napon:  12
Az utolsó belépés adatai:  1 11b5-20 753 2022-05-31
```

??? success "Megoldás – `sajátnév_athaladasok.py`"
    ```python
    # a) Beolvasás: minden sorból egy lista lesz [irány, azonosító, idő, dátum]
    athaladasok = []
    with open("athaladasok.txt", "r", encoding="utf-8") as fajl:
        for sor in fajl:
            adatok = sor.strip().split(" ")
            if len(adatok) == 4:                 # az esetleges üres sorokat kihagyjuk
                athaladasok.append(adatok)

    # b) Az áthaladások száma
    print("Az áthaladások száma ezen a napon: ", len(athaladasok))

    # c) Az utolsó belépés: hátulról keressük az első 1-es irányú sort
    i = len(athaladasok) - 1
    while i >= 0 and athaladasok[i][0] != "1":
        i -= 1
    if i >= 0:
        print("Az utolsó belépés adatai: ", " ".join(athaladasok[i]))
    else:
        print("Ezen a napon nem volt belépés.")
    ```

    ```text
    Az áthaladások száma ezen a napon:  12
    Az utolsó belépés adatai:  1 11b5-20 753 2022-05-31
    ```

    - **a)** A lista elemei maguk is listák (egy sor = egy áthaladás). A `strip()` levágja a sor végi sortörést – enélkül a dátum végén ott maradna a `\n`.
    - **b)** Az áthaladások száma a lista hossza. A mintában a kettőspont után **két** szóköz van: ezt a `print` adja, amely a vesszővel elválasztott értékek közé egy szóközt tesz (az első szöveg végén pedig már van egy).
    - **c)** Az utolsó belépés **nem feltétlenül az utolsó sor**! Ebben a fájlban véletlenül az, de ha a nap egy kilépéssel zárulna, az utolsó sor kiírása hibás eredményt adna. Ezért hátulról indulva megkeressük az első `1`-es irányú sort – ez a **keresés** programozási tétele, visszafelé.

!!! example "Próbáld ki!"
    Írj a fájl végére egy kilépést: `2 10b8-21 755 2022-05-31`. A helyes program továbbra is a `11b5-20` belépését írja ki, az áthaladások száma pedig 13 lesz. Ha a programod ilyenkor a kilépést írja ki, a c) feladatot csak ebben a fájlban oldotta meg jól.

## 3. Hatoslottó (18 pont)

> Készítsen programot `sajatnev_hatoslotto.py` azonosítóval.
>
> Kérje be a felhasználótól egyesével a tippjeit, összesen hatot, s ezeket a számokat tárolja el egy listában. (Feltételezheti, hogy a felhasználó a megfelelő intervallumból adja meg az input adatot.)
>
> A lista elemeit írja ki a `tippek.txt` fájlba! Ha a fájl nem létezik, a program hozza létre. Ebben a fájlban a felhasználó tippjei egymás mellett, egy sorban jelenjenek meg, egymástól tabulátorral elválasztva.
>
> Programozza le a lottósorsolást: hozzon létre véletlenszerűen 6 db számot a [1 ; 45] zárt intervallumból, s tárolja el egy listában.
>
> Hasonlítsa össze a felhasználó tippjeit a kisorsolt számokkal!
>
> Írja ki a shell (konzol) ablakba a két lista elemeit növekvő sorrendbe, valamint a találatok számát!

**Minta** (a sorsolt számok minden futtatáskor mások):

```text
Add meg egy tippedet:5
Add meg egy tippedet:11
Add meg egy tippedet:23
Add meg egy tippedet:44
Add meg egy tippedet:20
Add meg egy tippedet:37
[5, 11, 20, 23, 37, 44]
[8, 10, 13, 16, 31, 44]
Találatok száma:  1
```

??? success "Megoldás – `sajatnev_hatoslotto.py`"
    ```python
    import random

    # 1. A tippek bekérése
    tippek = []
    for i in range(6):
        tipp = int(input("Add meg egy tippedet: "))
        tippek.append(tipp)

    # 2. A tippek kiírása a fájlba, tabulátorral elválasztva, egy sorban
    with open("tippek.txt", "w", encoding="utf-8") as fajl:
        fajl.write("\t".join(str(t) for t in tippek))

    # 3. A sorsolás: 6 különböző szám az [1; 45] intervallumból
    nyeroszamok = random.sample(range(1, 46), 6)

    # 4. Az összehasonlítás és a kiírás
    talalat = 0
    for t in tippek:
        if t in nyeroszamok:
            talalat += 1

    print(sorted(tippek))
    print(sorted(nyeroszamok))
    print("Találatok száma: ", talalat)
    ```

    Egy lehetséges futás (a sorsolás miatt gépenként eltér):

    ```text
    Add meg egy tippedet: 5
    Add meg egy tippedet: 11
    Add meg egy tippedet: 23
    Add meg egy tippedet: 44
    Add meg egy tippedet: 20
    Add meg egy tippedet: 37
    [5, 11, 20, 23, 37, 44]
    [5, 8, 9, 17, 32, 37]
    Találatok száma:  2
    ```

    A `tippek.txt` tartalma (a nyilak tabulátort jelölnek):

    ```text
    5→11→23→44→20→37
    ```

    - **Fájlba írás:** a `"w"` mód létrehozza a fájlt, ha nem létezik (ha létezik, felülírja). A `"\t".join(...)` a számok **közé** tesz tabulátort – a `join` csak szövegeket fűz össze, ezért a számokat előbb `str`-ré alakítjuk.
    - **Sorsolás:** a `random.sample(range(1, 46), 6)` 6 **különböző** számot választ az 1–45 tartományból – a valódi lottón sem húzhatják ki kétszer ugyanazt a számot. A `range` felső határa nem számít bele, ezért 46.
    - **Kiírás növekvő sorrendben:** a `sorted()` egy rendezett **új** listát ad, az eredeti sorrend megmarad (a fájlba a beírás sorrendjében kerültek a tippek).
    - **Összehasonlítás:** megszámláljuk azokat a tippeket, amelyek szerepelnek a nyerőszámok között (`in`).

!!! tip "Sorsolás `random.sample` nélkül"
    Ha a `sample`-t nem ismered, a különböző számokat egy ciklussal is előállíthatod: addig húzol, amíg 6 szám nem lesz a listában, és csak azt teszed be, ami még nincs benne.

    ```python
    import random

    nyeroszamok = []
    while len(nyeroszamok) < 6:
        szam = random.randint(1, 45)        # a randint mindkét határt beleérti
        if szam not in nyeroszamok:
            nyeroszamok.append(szam)
    print(sorted(nyeroszamok))
    ```

    ```text
    [9, 16, 24, 35, 38, 39]
    ```

    (A kiírt számok gépenként eltérnek.) Ha a `not in` vizsgálat elmarad, ugyanaz a szám kétszer is bekerülhet – ilyenkor egy tipp kétszer is „találatnak” számíthat.

## Ellenőrzőlista beadás előtt

- [ ] Három külön `.py` fájl, a feladatban megadott nevekkel, a vizsgakönyvtárban.
- [ ] Minden `input()` kiírja, milyen adatot vár.
- [ ] Az `athaladasok.txt` a program mellett van, és a program hiba nélkül fut.
- [ ] A kiírás formája a mintát követi.
- [ ] A lottóprogram futtatása után létrejött a `tippek.txt`, és a számok tabulátorral elválasztva, egy sorban vannak benne.
