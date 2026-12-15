# Pékség – sütés és eladás: a feladat

Egy C# asztali alkalmazásfejlesztési vizsgafeladat: egy pékség egyhavi sütéseit és eladásait kell feldolgozni egy **konzolos** programban, majd az adatokat egy **Windows Forms** alkalmazásban megjeleníteni.

!!! info "Letöltések"
    - [pekseg.txt](adatok/pekseg.txt) – az adatfájl (UTF-8 kódolású)
    - [pekseg_feladatlap.pdf](adatok/pekseg_feladatlap.pdf) – az eredeti feladatlap

## A helyzet

Egy helyi pékségben különböző pékárukat sütnek és árulnak. A pékség minden nap **5:00 és 20:00** között tart nyitva, csak ebben az időszakban kerülhet bejegyzés a nyilvántartásba. Egy tranzakció egyféle pékárura vonatkozik.

A `pekseg.txt` egy hónap (30 nap) adatait tartalmazza. Minden sorban szóközzel elválasztva 6 adat áll:

| # | Adat | Típus | Leírás |
| :--: | :--- | :--- | :--- |
| 1 | nap | egész (1–30) | a hónap napja |
| 2 | időpont | szöveg (`óó:pp`) | a sütés (készletre vétel) vagy az eladás időpontja |
| 3 | pékáru | szöveg | a termék neve (pl. Kifli, Kakaóscsiga, Pogácsa) |
| 4 | dolgozó | egész (100–150) | az árut kezelő pék vagy eladó azonosítója |
| 5 | mennyiség | egész | a megsütött vagy eladott darabszám |
| 6 | kód | karakter | `S` – friss sütés (a készlet nő), `E` – eladás (a készlet csökken) |

```text
1 05:00 Kifli 101 50 S
1 05:15 Kakaóscsiga 102 30 S
1 07:10 Kifli 101 8 E
1 08:30 Kakaóscsiga 102 8 E
…
```

A sorok száma legfeljebb 100. Az adatok napok, azon belül időpont szerint rendezettek. A hónap első napján a pult **teljesen üres** volt.

## Konzolos feladatok

1. Készítsen egy `Pekseg` osztályt, amely tárolja a pékségben történt mozgásokat és a pékáruk aktuális készletét! Az osztály konstruktora olvassa be és tárolja a `pekseg.txt` adatait!
2. Írjon egy `utolso_eladott_termek()` metódust, amely visszaadja annak a pékárunak a nevét, amelyet utoljára adtak el! Az eredményt a minta szerint írja ki!
3. Készítsen egy `napi_forgalom(nap: int)` metódust, amely egy adott nap megsütött és eladott pékáruinak listáját adja vissza! Az eredményt a minta szerint írja ki!
4. Hozzon létre egy `elfogyott_a_ho_vegen()` metódust, amely meghatározza, hányféle pékáru nem volt már készleten a hónap végén!
5. Készítsen egy `legnagyobb_egyszeri_eladas()` metódust, amely meghatározza, melyik dolgozó adta el egy pékáruból a legnagyobb mennyiséget egyetlen alkalommal! Az eredményt írja ki!
6. Készítsen egy `main()` függvényt, amely létrehoz egy `Pekseg` példányt, és kipróbálja az összes metódust!

**Minta:**

```text
3. Feladat
Utolsó eladott pékáru: Kifli
4. Feladat
Adjon meg egy napot: 12
12. napi forgalom:
09:05 - Kifli (10) Eladás
13:40 - Kakaóscsiga (10) Eladás
5. Feladat
Teljesen elfogyott pékáruk száma a hónap végén: 3
6. Feladat
Legnagyobb egyszeri eladás: Zsemle (10) , Dolgozó száma: 103
```

!!! warning "Eltérő számozás"
    A feladatlap a feladatokat 1-től 6-ig számozza, a minta kiírásában viszont a 2. feladat eredménye „3. Feladat” címmel szerepel (és így tovább). A kimenetnél mindig a **mintát** kövesd – a megoldás is így írja ki.

## Windows Forms feladatok

1. Készítsen egy Windows Forms alkalmazást, amely beolvassa és megjeleníti a `pekseg.txt` tartalmát egy `DataGridView` vezérlőben!
2. Készítsen egy gombot, amely egy `Label` vezérlőben megjeleníti a legutoljára eladott pékárut!
3. Adjon hozzá egy dátumválasztót (`DateTimePicker`), amellyel kiválasztható egy nap, és egy gombot, amely a kiválasztott nap sütéseit és eladásait jeleníti meg a `DataGridView`-ban!

**Minta:**

![Indításkor a teljes adatállomány látszik](adatok/minta_teljes.png)

![A 22. napra szűrve, a gomb megnyomása után](adatok/minta_szurt.png)

## A megoldás részei

- [Konzolos megoldás](2_konzol.md) – a `Pekseg` osztály és a kiírások, feladatonként
- [Windows Forms megoldás](3_windows_forms.md) – a vizsgafeladat grafikus része
- [WPF-változat](4_wpf.md) – ugyanez WPF-ben, a 12. évfolyamon tanult eszközökkel
