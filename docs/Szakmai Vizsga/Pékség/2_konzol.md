# Pékség – konzolos megoldás

A konzolos részt feladatonként oldjuk meg. A projekt két fájlból áll: a `Pekseg.cs` tartalmazza az adatokat leíró `Mozgas` rekordot és a `Pekseg` osztályt, a `Program.cs` pedig a kiírásokat. A `Pekseg.cs`-t a grafikus megoldások **változtatás nélkül** újra felhasználják.

!!! info "Előkészítés"
    1. Visual Studio → *Create a new project* → **Console App** (C#, .NET), név: `Pekseg`.
    2. Töltsd le a [pekseg.txt](adatok/pekseg.txt) fájlt, és húzd be a projektbe (*Solution Explorer*).
    3. A fájl tulajdonságainál (++f4++): **Copy to Output Directory = Copy if newer**. Így a program a futtatáskor megtalálja a saját mappájában.
    4. *Project → Add Class…* → `Pekseg.cs`.

## 1. feladat – Az adatok tárolása

Egy sor egy **mozgást** ír le, ezért először egy típust készítünk a sor adatainak. Rekordot használunk: rövid, és csak olvasható adatot tárol. A rekordba kerül a sor feldolgozása is (`Sorbol`), valamint két kényelmi tulajdonság: a művelet szöveges neve (a kiíráshoz) és az, hogy eladás-e.

??? success "Megoldás – a `Mozgas` rekord"
    ```csharp
    // részlet – Pekseg.cs
    public record Mozgas(int Nap, string Idopont, string Termek, int DolgozoId, int Mennyiseg,
                         [property: Browsable(false)] char Kod)
    {
        public string Muvelet => Kod == 'S' ? "Sütés" : "Eladás";
        [Browsable(false)] public bool Eladas => Kod == 'E';

        public static Mozgas Sorbol(string sor)
        {
            string[] r = sor.Split(' ', StringSplitOptions.RemoveEmptyEntries);
            return new Mozgas(int.Parse(r[0]), r[1], r[2], int.Parse(r[3]), int.Parse(r[4]), r[5][0]);
        }
    }
    ```

    A `Browsable(false)` jelölés a grafikus résznek szól: a `DataGridView` a `Kod` és az `Eladas` oszlopot nem jeleníti meg (a pozicionális rekordparaméternél a `property:` előtag kell, hogy a jelölés a tulajdonságra kerüljön), helyette a beszédesebb `Muvelet` („Sütés”/„Eladás”) látszik – pont úgy, mint a mintán. (Ehhez a fájl elejére kell a `using System.ComponentModel;`.)

A `Pekseg` osztály a konstruktorban beolvassa a fájlt, eltárolja a mozgásokat, és közben vezeti a **készletet** termékenként: sütésnél hozzáadja, eladásnál levonja a mennyiséget. Mivel a hónap elején üres volt a pult, a végén a szótár a hónap végi készletet tartalmazza.

??? success "Megoldás – a `Pekseg` osztály konstruktora"
    ```csharp
    // részlet – Pekseg.cs
    public class Pekseg
    {
        public List<Mozgas> Mozgasok { get; } = new();
        public Dictionary<string, int> Keszlet { get; } = new();

        public Pekseg(string fajl)
        {
            foreach (string sor in File.ReadLines(fajl))
            {
                if (string.IsNullOrWhiteSpace(sor)) continue;     // az esetleges üres sorokat kihagyjuk
                Mozgas m = Mozgas.Sorbol(sor);
                Mozgasok.Add(m);
                int valtozas = m.Eladas ? -m.Mennyiseg : m.Mennyiseg;
                Keszlet[m.Termek] = Keszlet.GetValueOrDefault(m.Termek) + valtozas;
            }
        }
    }
    ```

    A `GetValueOrDefault` 0-t ad, ha a termék még nem szerepel a szótárban – így nem kell külön `if`-fel ellenőrizni.

## 2. feladat – Az utoljára eladott pékáru

Mivel a sorok időrendben vannak, az utolsó eladás a lista **utolsó** `E` kódú eleme.

??? success "Megoldás"
    ```csharp
    // részlet – a Pekseg osztályba
    public string utolso_eladott_termek() => Mozgasok.Last(m => m.Eladas).Termek;
    ```

    ```csharp
    // részlet – Program.cs
    Console.WriteLine("3. Feladat");
    Console.WriteLine($"Utolsó eladott pékáru: {pekseg.utolso_eladott_termek()}");
    ```

    LINQ nélkül: hátulról indulva az első eladás – `for (int i = Mozgasok.Count - 1; i >= 0; i--) if (Mozgasok[i].Eladas) return Mozgasok[i].Termek;`.

## 3. feladat – Napi forgalom

A metódus a megadott nap **összes** mozgását adja vissza, a kiírás a `Program.cs` feladata. A napot a felhasználó adja meg – érdemes ellenőrizni, hogy 1 és 30 közötti egész szám-e.

??? success "Megoldás"
    ```csharp
    // részlet – a Pekseg osztályba
    public List<Mozgas> napi_forgalom(int nap) => Mozgasok.Where(m => m.Nap == nap).ToList();
    ```

    ```csharp
    // részlet – Program.cs
    Console.WriteLine("4. Feladat");
    int nap = NapotBeker();
    Console.WriteLine($"{nap}. napi forgalom:");
    var forgalom = pekseg.napi_forgalom(nap);
    if (forgalom.Count == 0) Console.WriteLine("Ezen a napon nem volt forgalom.");
    foreach (Mozgas m in forgalom)
        Console.WriteLine($"{m.Idopont} - {m.Termek} ({m.Mennyiseg}) {m.Muvelet}");

    static int NapotBeker()
    {
        while (true)
        {
            Console.Write("Adjon meg egy napot: ");
            if (int.TryParse(Console.ReadLine(), out int nap) && nap >= 1 && nap <= 30) return nap;
            Console.WriteLine("1 és 30 közötti egész számot adjon meg!");
        }
    }
    ```

    A metódus **listát** ad vissza, nem kiír: így a grafikus felület is használhatja (a `DataGridView` forrásaként).

## 4. feladat – A hónap végére elfogyott pékáruk

A készletszótárban azok a termékek fogytak el, amelyeknek a hónap végi készlete 0. (A `<= 0` feltétel akkor is helyesen számol, ha az adatokban hiba miatt negatív készlet adódna.)

??? success "Megoldás"
    ```csharp
    // részlet – a Pekseg osztályba
    public int elfogyott_a_ho_vegen() => Keszlet.Count(k => k.Value <= 0);
    ```

    A hónap végi készlet a mintaadatokkal: Kifli 25, Kakaóscsiga 0, Zsemle 0, Pogácsa 0 – vagyis **3** féle pékáru fogyott el.

## 5. feladat – A legnagyobb egyszeri eladás

Maximumkiválasztás az eladások között. Ha több eladás is ugyanakkora, az **első** marad meg (szigorú `>` összehasonlítás) – a minta is ezt mutatja: az első 10 darabos eladás az 1. napi Zsemle a 103-as dolgozótól.

??? success "Megoldás"
    ```csharp
    // részlet – a Pekseg osztályba
    public Mozgas legnagyobb_egyszeri_eladas()
    {
        Mozgas? max = null;
        foreach (Mozgas m in Mozgasok)
            if (m.Eladas && (max is null || m.Mennyiseg > max.Mennyiseg)) max = m;
        return max ?? throw new InvalidOperationException("Nem volt eladás.");
    }
    ```

    ```csharp
    // részlet – Program.cs
    Console.WriteLine("6. Feladat");
    Mozgas max = pekseg.legnagyobb_egyszeri_eladas();
    Console.WriteLine($"Legnagyobb egyszeri eladás: {max.Termek} ({max.Mennyiseg}) , Dolgozó száma: {max.DolgozoId}");
    ```

    A metódus az egész mozgást adja vissza, így a kiírás a terméket, a mennyiséget és a dolgozót is eléri. A LINQ-os `MaxBy(m => m.Mennyiseg)` ugyanígy az első legnagyobbat adná: `Mozgasok.Where(m => m.Eladas).MaxBy(m => m.Mennyiseg)!`.

## 6. feladat – A teljes program

A `Main` létrehozza a `Pekseg` példányt, és sorban kipróbálja a metódusokat. Az alábbi kód egyetlen fájlban tartalmazza a teljes megoldást (Visual Studióban érdemes a `Mozgas` rekordot és a `Pekseg` osztályt a `Pekseg.cs`-be tenni).

**Példa futás:**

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

??? success "Megoldás – a teljes program"
    ```csharp
    // Próbabemenet: 12
    using System.ComponentModel;
    using System.IO;
    using System.Text;

    class Program
    {
        static void Main()
        {
            Console.OutputEncoding = Encoding.UTF8;          // az ékezetek helyes megjelenítéséhez
            var pekseg = new Pekseg("pekseg.txt");

            Console.WriteLine("3. Feladat");
            Console.WriteLine($"Utolsó eladott pékáru: {pekseg.utolso_eladott_termek()}");

            Console.WriteLine("4. Feladat");
            int nap = NapotBeker();
            Console.WriteLine($"{nap}. napi forgalom:");
            var forgalom = pekseg.napi_forgalom(nap);
            if (forgalom.Count == 0) Console.WriteLine("Ezen a napon nem volt forgalom.");
            foreach (Mozgas m in forgalom)
                Console.WriteLine($"{m.Idopont} - {m.Termek} ({m.Mennyiseg}) {m.Muvelet}");

            Console.WriteLine("5. Feladat");
            Console.WriteLine($"Teljesen elfogyott pékáruk száma a hónap végén: {pekseg.elfogyott_a_ho_vegen()}");

            Console.WriteLine("6. Feladat");
            Mozgas max = pekseg.legnagyobb_egyszeri_eladas();
            Console.WriteLine($"Legnagyobb egyszeri eladás: {max.Termek} ({max.Mennyiseg}) , Dolgozó száma: {max.DolgozoId}");
        }

        static int NapotBeker()
        {
            while (true)
            {
                Console.Write("Adjon meg egy napot: ");
                if (int.TryParse(Console.ReadLine(), out int nap) && nap >= 1 && nap <= 30) return nap;
                Console.WriteLine("1 és 30 közötti egész számot adjon meg!");
            }
        }
    }

    public record Mozgas(int Nap, string Idopont, string Termek, int DolgozoId, int Mennyiseg,
                         [property: Browsable(false)] char Kod)
    {
        public string Muvelet => Kod == 'S' ? "Sütés" : "Eladás";
        [Browsable(false)] public bool Eladas => Kod == 'E';

        public static Mozgas Sorbol(string sor)
        {
            string[] r = sor.Split(' ', StringSplitOptions.RemoveEmptyEntries);
            return new Mozgas(int.Parse(r[0]), r[1], r[2], int.Parse(r[3]), int.Parse(r[4]), r[5][0]);
        }
    }

    public class Pekseg
    {
        public List<Mozgas> Mozgasok { get; } = new();
        public Dictionary<string, int> Keszlet { get; } = new();

        public Pekseg(string fajl)
        {
            foreach (string sor in File.ReadLines(fajl))
            {
                if (string.IsNullOrWhiteSpace(sor)) continue;
                Mozgas m = Mozgas.Sorbol(sor);
                Mozgasok.Add(m);
                int valtozas = m.Eladas ? -m.Mennyiseg : m.Mennyiseg;
                Keszlet[m.Termek] = Keszlet.GetValueOrDefault(m.Termek) + valtozas;
            }
        }

        public string utolso_eladott_termek() => Mozgasok.Last(m => m.Eladas).Termek;

        public List<Mozgas> napi_forgalom(int nap) => Mozgasok.Where(m => m.Nap == nap).ToList();

        public int elfogyott_a_ho_vegen() => Keszlet.Count(k => k.Value <= 0);

        public Mozgas legnagyobb_egyszeri_eladas()
        {
            Mozgas? max = null;
            foreach (Mozgas m in Mozgasok)
                if (m.Eladas && (max is null || m.Mennyiseg > max.Mennyiseg)) max = m;
            return max ?? throw new InvalidOperationException("Nem volt eladás.");
        }
    }
    ```

!!! note "A metódusnevekről"
    A feladatlap Python-stílusú neveket ad (`utolso_eladott_termek`), C#-ban viszont a metódusnevek szokás szerint PascalCase-ek (`UtolsoEladottTermek`). A vizsgán érdemes a **feladatlapon megadott** neveket használni, mert a javító ezek alapján keresi a megoldást – a megoldás is ezért tartja meg őket.

## Gyakori hibák

| Hiba | Tünet | Megoldás |
| :--- | :--- | :--- |
| a fájl nincs a kimeneti mappában | `FileNotFoundException` | *Copy to Output Directory = Copy if newer* |
| hiányzó `Console.OutputEncoding` | olvashatatlan ékezetek (pl. „Kakaóscsiga”, „Sütés”) | `Console.OutputEncoding = Encoding.UTF8;` |
| az időpontot számmá alakítjuk | „9:05” jelenik meg „09:05” helyett | az időpont maradjon szöveg (a fájl már rendezett) |
| a `>=` a maximumkeresésben | az utolsó 10 darabos eladás jelenik meg (a 30. napi Zsemle, 101-es dolgozó) | szigorú `>` – az első maximum marad |
| a készletet csak az eladásokból számoljuk | rossz darabszám a 4. feladatban | sütésnél hozzáadni, eladásnál levonni |
