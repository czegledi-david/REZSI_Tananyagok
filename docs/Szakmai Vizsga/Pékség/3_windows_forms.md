# Pékség – Windows Forms megoldás

A feladatlap a grafikus részt **Windows Forms**-ban kéri, a vezérlők nevével együtt (`DataGridView`, `Label`, `DateTimePicker`). Ezért ezt a megoldást Windows Formsban készítjük el. Ha a WPF-et jobban ismered, [ugyanez a feladat WPF-ben](4_wpf.md) is ki van dolgozva – a vizsgán viszont mindig azt a technológiát használd, amelyet a feladatlap megnevez.

A logika **nem** változik: a konzolos megoldás `Pekseg.cs` fájlját (a `Mozgas` rekorddal és a `Pekseg` osztállyal) változtatás nélkül átvesszük. A formon csak a megjelenítés és a gombok eseménykezelése van.

![A kész alkalmazás a 22. napra szűrve](adatok/minta_szurt.png)

## 1. lépés – A projekt

1. Visual Studio → *Create a new project* → **Windows Forms App** (C#, .NET – **nem** a „.NET Framework” változat), név: `PeksegForms`.
2. Másold a projektbe a konzolos megoldás [`Pekseg.cs`](2_konzol.md#1-feladat-az-adatok-tarolasa) fájlját (*Project → Add Existing Item…*), és a [pekseg.txt](adatok/pekseg.txt) fájlt is.
3. A `pekseg.txt` tulajdonságainál: **Copy to Output Directory = Copy if newer**.

!!! tip "A `Pekseg.cs` eleje"
    A Windows Forms és a WPF projekt nem mindig ad hozzá automatikusan minden `using`-ot, ezért a `Pekseg.cs` elején szerepeljen: `using System.ComponentModel;` és `using System.IO;`.

## 2. lépés – A felület

Húzd a formra a vezérlőket az eszköztárból (*Toolbox*), és állítsd be a tulajdonságaikat (*Properties*, ++f4++):

| Vezérlő | `(Name)` | Fontosabb beállítások |
| :--- | :--- | :--- |
| `DataGridView` | `dgvMozgasok` | `ReadOnly = True`, `AllowUserToAddRows = False`, `AutoSizeColumnsMode = Fill` |
| `Label` | `lblUtolso` | `Text` üres, `Font` félkövér |
| `Button` | `btnUtolso` | `Text = Utolsó eladott pékáru` |
| `DateTimePicker` | `dtpNap` | (alapbeállítás) |
| `Button` | `btnSzures` | `Text = Szűrés dátum szerint` |

Ezután hozd létre az eseménykezelőket:

- a gombokon **dupla kattintás** → létrejön a `btnUtolso_Click` és a `btnSzures_Click`;
- a form üres részén dupla kattintás → létrejön a `Form1_Load` (betöltéskor fut le).

## 3. lépés – A kód

??? success "Megoldás – `Form1.cs`"
    ```csharp
    // részlet – Form1.cs (Windows Forms projekt)
    namespace PeksegForms;

    public partial class Form1 : Form
    {
        private Pekseg? pekseg;

        public Form1()
        {
            InitializeComponent();
        }

        // 1. feladat: beolvasás és a teljes adatállomány megjelenítése
        private void Form1_Load(object sender, EventArgs e)
        {
            try
            {
                pekseg = new Pekseg("pekseg.txt");
                dgvMozgasok.DataSource = pekseg.Mozgasok;
            }
            catch (Exception ex) when (ex is IOException or FormatException or IndexOutOfRangeException)
            {
                MessageBox.Show($"Nem sikerült beolvasni a pekseg.txt fájlt:\n{ex.Message}", "Hiba",
                    MessageBoxButtons.OK, MessageBoxIcon.Error);
                btnUtolso.Enabled = btnSzures.Enabled = false;
            }
        }

        // 2. feladat: az utoljára eladott pékáru a címkében
        private void btnUtolso_Click(object sender, EventArgs e)
        {
            lblUtolso.Text = $"Utolsó eladott pékáru: {pekseg!.utolso_eladott_termek()}";
        }

        // 3. feladat: a kiválasztott nap mozgásai
        private void btnSzures_Click(object sender, EventArgs e)
        {
            int nap = dtpNap.Value.Day;
            dgvMozgasok.DataSource = pekseg!.napi_forgalom(nap);
        }
    }
    ```

Néhány magyarázat:

- **`DataSource`**: a `DataGridView` egy listát kap, és a lista elemeinek **tulajdonságaiból** maga készíti el az oszlopokat (Nap, Idopont, Termek, DolgozoId, Mennyiseg, Muvelet). A `Kod` és az `Eladas` tulajdonság a `[Browsable(false)]` jelölés miatt nem jelenik meg.
- **Szűrés**: a `DateTimePicker` teljes dátumot ad, nekünk csak a **nap** kell belőle: `dtpNap.Value.Day`. A szűrés után a táblázat forrása a `napi_forgalom` által visszaadott (kisebb) lista lesz – ugyanazt a metódust használjuk, mint a konzolos részben.
- A fájl hiánya vagy hibás sora esetén a program nem omlik össze: hibaüzenetet ad, és letiltja a gombokat.

??? example "A felület kódból – `Form1.Designer.cs`"
    A tervező (*Designer*) a vezérlők beállításait ebbe a fájlba írja. Kézzel nem kell szerkeszteni – ha valami nem úgy működik, ahogy várod, itt ellenőrizheted, mi lett beállítva.

    ```csharp
    // részlet – Form1.Designer.cs
    namespace PeksegForms;

    partial class Form1
    {
        private System.ComponentModel.IContainer components = null;

        protected override void Dispose(bool disposing)
        {
            if (disposing && (components != null)) components.Dispose();
            base.Dispose(disposing);
        }

        private void InitializeComponent()
        {
            dgvMozgasok = new DataGridView();
            lblUtolso = new Label();
            btnUtolso = new Button();
            dtpNap = new DateTimePicker();
            btnSzures = new Button();
            ((System.ComponentModel.ISupportInitialize)dgvMozgasok).BeginInit();
            SuspendLayout();

            dgvMozgasok.AllowUserToAddRows = false;
            dgvMozgasok.AllowUserToDeleteRows = false;
            dgvMozgasok.ReadOnly = true;
            dgvMozgasok.AutoSizeColumnsMode = DataGridViewAutoSizeColumnsMode.Fill;
            dgvMozgasok.Location = new Point(40, 12);
            dgvMozgasok.Name = "dgvMozgasok";
            dgvMozgasok.Size = new Size(640, 300);

            lblUtolso.AutoSize = true;
            lblUtolso.Font = new Font("Segoe UI", 9F, FontStyle.Bold);
            lblUtolso.Location = new Point(40, 325);
            lblUtolso.Name = "lblUtolso";

            btnUtolso.Font = new Font("Segoe UI", 12F, FontStyle.Bold);
            btnUtolso.Location = new Point(40, 360);
            btnUtolso.Name = "btnUtolso";
            btnUtolso.Size = new Size(145, 50);
            btnUtolso.Text = "Utolsó eladott pékáru";
            btnUtolso.Click += btnUtolso_Click;

            dtpNap.Location = new Point(240, 375);
            dtpNap.Name = "dtpNap";
            dtpNap.Size = new Size(200, 23);

            btnSzures.Font = new Font("Segoe UI", 12F, FontStyle.Bold);
            btnSzures.Location = new Point(535, 360);
            btnSzures.Name = "btnSzures";
            btnSzures.Size = new Size(145, 50);
            btnSzures.Text = "Szűrés dátum szerint";
            btnSzures.Click += btnSzures_Click;

            AutoScaleDimensions = new SizeF(7F, 15F);
            AutoScaleMode = AutoScaleMode.Font;
            ClientSize = new Size(720, 430);
            Controls.Add(dgvMozgasok);
            Controls.Add(lblUtolso);
            Controls.Add(btnUtolso);
            Controls.Add(dtpNap);
            Controls.Add(btnSzures);
            Name = "Form1";
            Text = "Pékség";
            Load += Form1_Load;
            ((System.ComponentModel.ISupportInitialize)dgvMozgasok).EndInit();
            ResumeLayout(false);
            PerformLayout();
        }

        private DataGridView dgvMozgasok;
        private Label lblUtolso;
        private Button btnUtolso;
        private DateTimePicker dtpNap;
        private Button btnSzures;
    }
    ```

## Továbbfejlesztési ötletek

A vizsgafeladat ennyit kér, gyakorlásnak viszont érdemes kipróbálni:

- **„Összes” gomb**, amely visszaállítja a teljes listát: `dgvMozgasok.DataSource = pekseg.Mozgasok;`.
- **Szűrés azonnal**, gomb nélkül: a `DateTimePicker` `ValueChanged` eseményében ugyanaz a kód, mint a `btnSzures_Click`-ben.
- A 31. nap kiválasztásakor üres a táblázat (a fájlban 30 nap van) – egy `MessageBox` jelezheti, hogy aznapra nincs adat, vagy a `MinDate`/`MaxDate` tulajdonsággal egy 30 napos hónapra korlátozható a választás.
- **Szép oszlopfejlécek**: a `DataSource` beállítása után pl. `dgvMozgasok.Columns["Idopont"].HeaderText = "Időpont";`.
