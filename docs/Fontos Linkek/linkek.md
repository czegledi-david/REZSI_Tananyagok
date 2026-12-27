# Szükséges szoftverek és hasznos linkek

Az otthoni gyakorláshoz és a házi feladatokhoz ugyanazokat a programokat érdemes feltenned, amelyeket az órákon is használunk. Minden itt felsorolt program **ingyenes**, és mindegyiknél a **hivatalos** letöltőoldal linkje szerepel – más oldalakról ne tölts le telepítőt!

!!! info "Utoljára ellenőrizve: 2026. december 14."
    A verziószámok ehhez a dátumhoz képest érvényesek. A programok rendszeresen frissülnek – ha nálad már újabb verzió jelenik meg, nyugodtan azt telepítsd.

## Gyors áttekintés

| Mire kell? | Program | Aktuális verzió | Hol használjuk? |
| :--- | :--- | :--- | :--- |
| C# programozás, WPF | **Visual Studio Community 2026** | 18.x, .NET 10 (LTS) | C#, 11–13. évfolyam, szakmai vizsga |
| Python programozás | **Python** (Python install manager) | 3.15 | 10. évfolyam, Python tananyag |
| Kódszerkesztő | **Visual Studio Code** | havonta frissül | Python, HTML, CSS, JavaScript |
| Adatbázis-kezelés | **XAMPP** (MariaDB + phpMyAdmin) | 8.5.x | adatbázis-kezelés, SQL |
| Verziókövetés | **Git** | – | GitHub, saját projektek |

---

## C# és .NET

### Visual Studio Community 2026

A C# programozás fő eszköze: ebben készülnek a konzolos programok, a **WPF** és a Windows Forms asztali alkalmazások, és a szakmai vizsgán is ezt fogod használni. A Community kiadás tanulóknak és magánszemélyeknek ingyenes.

* **Letöltés:** [visualstudio.microsoft.com/downloads](https://visualstudio.microsoft.com/downloads/) → *Visual Studio Community 2026*

!!! warning "Telepítéskor ezt jelöld be!"
    A telepítő (Visual Studio Installer) elindítása után a **Workloads** (Számítási feladatok) fülön pipáld be a **.NET desktop development** (.NET asztali fejlesztés) csomagot. Ez tartalmazza a konzolos, a WPF- és a Windows Forms-projektsablonokat, valamint a .NET SDK-t is – külön .NET-et nem kell letöltened.

!!! tip "Van még Visual Studio 2022 a gépeden?"
    A 2022-es változat is megfelel, a projektek kölcsönösen megnyithatók. Ha a 2026-osat telepíted mellé, a telepítő felajánlja, hogy átveszi a régi beállításaidat és csomagjaidat.

### .NET SDK (csak VS Code-hoz)

Ha C# programot nem a Visual Studióban, hanem a VS Code-ban szeretnél írni, külön kell telepítened a .NET SDK-t. Az aktuális hosszú támogatású (LTS) változat a **.NET 10**.

* **Letöltés:** [dotnet.microsoft.com/download](https://dotnet.microsoft.com/download)

---

## Python

### Python (Python install manager)

Windowson a Python telepítésének ajánlott módja már a **Python install manager** (telepítéskezelő): ez feltelepíti a legújabb Pythont, beállítja a `python` és a `py` parancsot, és később a frissítéseket is kezeli. Az aktuális stabil változat a **Python 3.15**.

* **Letöltés:** [python.org/downloads](https://www.python.org/downloads/) – vagy a **Microsoft Store**-ban keress rá: *Python install manager*

!!! tip "Telepítés után ellenőrizd"
    Nyiss egy parancssort (Start → *cmd* vagy *Terminál*), és írd be: `python --version`. Ha kiírja a verziót (pl. `Python 3.15.3`), minden rendben van.

!!! danger "Ha a régi, hagyományos telepítőt (.exe) használod"
    A python.org-on egyelőre még elérhető a régi típusú telepítő is (a 3.16-os verziótól már nem lesz). Ha azt választod, az első ablak alján **kötelező bepipálni** az **`Add python.exe to PATH`** négyzetet, különben a parancssor és a VS Code nem találja meg a Pythont. A telepítéskezelőnél ezzel nem kell foglalkoznod.

### IDLE – az első lépésekhez

A 10. évfolyamon az **IDLE** fejlesztőkörnyezettel kezdünk: ez a Pythonnal együtt települ, nem kell külön letölteni. A Start menüben keress rá: *IDLE*. Ha nem találod, parancssorból is elindítható: `py -m idlelib`.

### Thonny (ajánlott, nem kötelező)

Kezdőknek készült Python-szerkesztő: lépésenként futtatja a programot, és közben mutatja a változók értékét – nagyon hasznos, ha nem érted, mit csinál egy ciklus.

* **Letöltés:** [thonny.org](https://thonny.org/)

---

## Visual Studio Code

A legnépszerűbb ingyenes kódszerkesztő. Ebben írjuk a haladóbb Python-programokat, valamint a HTML-, CSS- és JavaScript-kódot. **Nem azonos** a Visual Studióval: sokkal könnyebb, és bővítményekkel lehet felszerelni. Magától frissül, ezért a verziószámmal nem kell foglalkoznod.

* **Letöltés:** [code.visualstudio.com](https://code.visualstudio.com/)

!!! tip "Ajánlott bővítmények"
    A bal oldali sáv **Extensions** ikonjára (négy kocka) kattintva, vagy a ++ctrl+shift+x++ billentyűkkel kereshetsz bővítményt:

    | Bővítmény | Kiadó | Mire jó? |
    | :--- | :--- | :--- |
    | **Python** | Microsoft | Python-programok futtatása, hibakeresés, kódkiegészítés |
    | **Live Server** | Ritwick Dey | HTML-oldalak élő előnézete a böngészőben |
    | **C# Dev Kit** | Microsoft | C# a VS Code-ban (csak ha nem a Visual Studiót használod) |
    | **Material Icon Theme** | Philipp Kief | szebb, könnyebben felismerhető fájlikonok |

---

## Adatbázis-kezelés

### XAMPP

A XAMPP egyetlen telepítővel felteszi a gépedre az **Apache** webszervert, a **MariaDB** adatbázis-szervert (a MySQL-lel kompatibilis változat) és a **phpMyAdmin** webes kezelőfelületet. Az adatbázis-kezelés órákon ezzel dolgozunk.

* **Letöltés:** [apachefriends.org/download.html](https://www.apachefriends.org/download.html) – Windowsra válaszd a **legújabb** (jelenleg **8.5.x**) csomagot

A jelenlegi Windows-csomag fő összetevői: Apache 2.4, **MariaDB 10.11**, **phpMyAdmin 5.2.3**, PHP 8.5.

!!! warning "Telepítési tippek"
    - Telepítsd az alapértelmezett **`C:\xampp`** mappába, **ne** a `Program Files`-ba – ott a Windows jogosultságkezelése miatt a XAMPP nem tud rendesen írni.
    - Ha a telepítő a vírusirtóra vagy a felhasználói fiókok felügyeletére (UAC) figyelmeztet, nyugodtan folytasd az **OK** gombbal.
    - Az összetevők közül az **Apache**, a **MySQL** és a **phpMyAdmin** kell; a többit kihagyhatod.

**Használat:**

1. Indítsd el a **XAMPP Control Panel** programot.
2. Kattints az **Apache** és a **MySQL** sor melletti **Start** gombra – ha a modul neve zöld hátteret kap, fut.
3. A böngészőben nyisd meg: [http://localhost/phpmyadmin](http://localhost/phpmyadmin)
4. Alapértelmezés szerint a felhasználó **`root`**, jelszó **nincs**.
5. Munka végén a **Stop** gombokkal állítsd le a szolgáltatásokat.

??? question "Gyakori hibák és megoldásuk"
    | Hiba | Ok | Megoldás |
    | :--- | :--- | :--- |
    | Az Apache nem indul, „Port 80 in use” | Egy másik program (pl. IIS, egy másik webszerver) foglalja a 80-as portot | Zárd be a másik programot; vagy a Control Panelben *Config → Apache (httpd.conf)*: a `Listen 80` sort írd át `Listen 8080`-ra, és a címet így nyisd meg: `http://localhost:8080/phpmyadmin` |
    | A MySQL nem indul, „Port 3306 in use” | Fut egy másik MySQL- vagy MariaDB-szerver a gépen | Állítsd le a másikat (*Szolgáltatások* / *Services* → MySQL → Leállítás) |
    | „MySQL shutdown unexpectedly” | Általában a gép váratlan kikapcsolása után sérült adatfájlok | **Ne törölj semmit!** Készíts másolatot a `C:\xampp\mysql\data` mappáról, és szólj a tanárnak – az adatbázisok általában helyreállíthatók |
    | A phpMyAdmin „Access denied” hibát ír | Valaki jelszót állított be a `root` felhasználónak | Használd a beállított jelszót, vagy kérj segítséget |

### Adatbázis elérése programból

Ha C#-ból vagy Pythonból szeretnél a XAMPP adatbázisához csatlakozni, egy kiegészítő csomagra (**adatbázis-meghajtóra**) van szükség:

| Nyelv | Csomag | Telepítés |
| :--- | :--- | :--- |
| C# | **MySqlConnector** (NuGet) | Visual Studióban: jobb klikk a projekten → *Manage NuGet Packages…* → keresd: `MySqlConnector`; vagy parancssorból: `dotnet add package MySqlConnector` |
| Python | **mysql-connector-python** | parancssorból: `pip install mysql-connector-python` |

A kapcsolódás adatai a XAMPP alapbeállításával: szerver `localhost`, felhasználó `root`, jelszó üres, port `3306`. C#-ban például így néz ki a kapcsolati szöveg (*connection string*):

```text
Server=localhost;User ID=root;Password=;Database=iskola
```

---

## Verziókövetés

### Git

A Git kezeli a kódod verzióit, és ezzel töltöd fel a projektjeidet a GitHubra (vagy töltesz le onnan másokét).

* **Letöltés:** [git-scm.com/downloads](https://git-scm.com/downloads)

*Telepítéskor nyugodtan hagyj mindent az alapbeállításon.* A Git használatát a [Github Alapok](../Github%20Alapok/1.md) fejezet mutatja be.

### GitHub Desktop (nem kötelező)

Ha a parancssor helyett grafikus felületen szeretnéd kezelni a GitHub-tárolóidat.

* **Letöltés:** [desktop.github.com](https://desktop.github.com/)

!!! tip "GitHub diákoknak"
    Iskolai e-mail-címmel igényelheted a **GitHub Education** diákcsomagot, amely sok fejlesztői eszközt ingyen ad: [education.github.com](https://education.github.com/)

---

## Dokumentációk és gyakorló oldalak

| Téma | Oldal | Mire jó? |
| :--- | :--- | :--- |
| C# | [Microsoft Learn – C# dokumentáció](https://learn.microsoft.com/hu-hu/dotnet/csharp/) | A nyelv hivatalos leírása, sok részben magyarul is |
| WPF | [Microsoft Learn – WPF](https://learn.microsoft.com/hu-hu/dotnet/desktop/wpf/) | Vezérlők, XAML, adatkötés |
| C# online | [dotnetfiddle.net](https://dotnetfiddle.net/) | C#-kód futtatása a böngészőben, telepítés nélkül |
| Python | [docs.python.org](https://docs.python.org/3/) | A Python hivatalos dokumentációja |
| Python, vizuálisan | [pythontutor.com](https://pythontutor.com/) | Lépésenként mutatja, mi történik a változókkal – ciklusok, listák megértéséhez ideális |
| SQL | [W3Schools SQL](https://www.w3schools.com/sql/) | SQL-utasítások példákkal, böngészőben kipróbálható |
| MariaDB | [mariadb.com/docs](https://mariadb.com/docs/) | A MariaDB hivatalos dokumentációja |
| phpMyAdmin | [docs.phpmyadmin.net](https://docs.phpmyadmin.net/) | A phpMyAdmin kezelése |
| Folyamatábra | [app.diagrams.net](https://app.diagrams.net/) | Folyamatábra és UML rajzolása a böngészőben |
| Folyamatábra szövegből | [mermaid.live](https://mermaid.live/) | Mermaid-ábrák készítése (a tananyag ábrái is így készültek) |

---

> 💡 **Kérdésed van a telepítéssel kapcsolatban?**
> Ha bármelyik program telepítésénél hibaüzenetet kapsz, vagy elakadsz, ne ess pánikba! Készíts egy képernyőképet a hibáról (++win+shift+s++), és keress meg vele!
