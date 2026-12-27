# Pékség – WPF-változat

A vizsgafeladat Windows Formst kér, a 12. évfolyamon viszont a **WPF**-et tanultuk. Ez az oldal megmutatja, hogyan készül el ugyanaz a feladat WPF-ben – és közben azt is, hogy a két technológia vezérlői hogyan feleltethetők meg egymásnak. A logika itt sem változik: a konzolos megoldás `Pekseg.cs` fájlját átvesszük.

!!! warning "Melyiket a vizsgán?"
    Ha a feladatlap megnevezi a technológiát vagy a vezérlőket (mint itt: Windows Forms, `DataGridView`, `DateTimePicker`), **azt** használd. A WPF-változat gyakorlásra és összehasonlításra való.

## Megfeleltetés

| Windows Forms | WPF | Megjegyzés |
| :--- | :--- | :--- |
| `DataGridView` + `DataSource` | `DataGrid` + `ItemsSource` | az oszlopok WPF-ben XAML-ben is megadhatók |
| `Label` + `Text` | `TextBlock` + `Text` (vagy `Label` + `Content`) | |
| `DateTimePicker` + `Value` | `DatePicker` + `SelectedDate` | a `SelectedDate` lehet `null` (nincs kiválasztva) |
| `Button.Click` | `Button.Click` | WPF-ben `RoutedEventArgs` a paraméter |
| `Form1_Load` | `Window_Loaded` | |
| abszolút pozíció (`Location`) | elrendezés (`Grid`, `DockPanel`) | átméretezéskor is jól mutat |

## 1. lépés – A projekt

1. Visual Studio → *Create a new project* → **WPF Application** (C#, .NET), név: `PeksegWpf`.
2. Add hozzá a [`Pekseg.cs`](2_konzol.md#1-feladat-az-adatok-tarolasa) és a [pekseg.txt](adatok/pekseg.txt) fájlt; a `pekseg.txt`-nél **Copy to Output Directory = Copy if newer**.
3. A `Pekseg.cs` elején legyen ott a `using System.IO;` és a `using System.ComponentModel;` (a WPF projekt a `System.IO`-t nem adja hozzá automatikusan).

## 2. lépés – A felület (XAML)

Az ablak három sorból áll: felül a táblázat (kitölti a maradék helyet), alatta a címke, legalul a gombok és a dátumválasztó.

??? success "Megoldás – `MainWindow.xaml`"
    ```xml
    <Window x:Class="PeksegWpf.MainWindow"
            xmlns="http://schemas.microsoft.com/winfx/2006/xaml/presentation"
            xmlns:x="http://schemas.microsoft.com/winfx/2006/xaml"
            Title="Pékség" Height="480" Width="760" Loaded="Window_Loaded">
        <Grid Margin="16">
            <Grid.RowDefinitions>
                <RowDefinition Height="*"/>
                <RowDefinition Height="Auto"/>
                <RowDefinition Height="Auto"/>
            </Grid.RowDefinitions>

            <DataGrid x:Name="dgMozgasok" AutoGenerateColumns="False" IsReadOnly="True" CanUserAddRows="False">
                <DataGrid.Columns>
                    <DataGridTextColumn Header="Nap" Binding="{Binding Nap}"/>
                    <DataGridTextColumn Header="Időpont" Binding="{Binding Idopont}"/>
                    <DataGridTextColumn Header="Termék" Binding="{Binding Termek}" Width="*"/>
                    <DataGridTextColumn Header="Dolgozó" Binding="{Binding DolgozoId}"/>
                    <DataGridTextColumn Header="Mennyiség" Binding="{Binding Mennyiseg}"/>
                    <DataGridTextColumn Header="Művelet" Binding="{Binding Muvelet}"/>
                </DataGrid.Columns>
            </DataGrid>

            <TextBlock x:Name="tbUtolso" Grid.Row="1" FontWeight="Bold" Margin="0,10"/>

            <DockPanel Grid.Row="2" LastChildFill="False">
                <Button x:Name="btnUtolso" DockPanel.Dock="Left" Content="Utolsó eladott pékáru"
                        Padding="16,8" FontWeight="Bold" Click="btnUtolso_Click"/>
                <Button x:Name="btnSzures" DockPanel.Dock="Right" Content="Szűrés dátum szerint"
                        Padding="16,8" FontWeight="Bold" Click="btnSzures_Click"/>
                <DatePicker x:Name="dpNap" DockPanel.Dock="Right" Margin="0,0,16,0"
                            VerticalAlignment="Center" Width="160"/>
            </DockPanel>
        </Grid>
    </Window>
    ```

    Az oszlopokat itt **kézzel** adjuk meg (`AutoGenerateColumns="False"`): így ékezetes fejléceket írhatunk, és csak a szükséges oszlopok jelennek meg. A `Binding` a `Mozgas` rekord tulajdonságaira hivatkozik.

## 3. lépés – A kód

??? success "Megoldás – `MainWindow.xaml.cs`"
    ```csharp
    // részlet – MainWindow.xaml.cs (WPF projekt)
    using System.IO;
    using System.Windows;

    namespace PeksegWpf;

    public partial class MainWindow : Window
    {
        private Pekseg? pekseg;

        public MainWindow()
        {
            InitializeComponent();
        }

        private void Window_Loaded(object sender, RoutedEventArgs e)
        {
            try
            {
                pekseg = new Pekseg("pekseg.txt");
                dgMozgasok.ItemsSource = pekseg.Mozgasok;
            }
            catch (Exception ex) when (ex is IOException or FormatException or IndexOutOfRangeException)
            {
                MessageBox.Show($"Nem sikerült beolvasni a pekseg.txt fájlt:\n{ex.Message}", "Hiba",
                    MessageBoxButton.OK, MessageBoxImage.Error);
                btnUtolso.IsEnabled = btnSzures.IsEnabled = false;
            }
        }

        private void btnUtolso_Click(object sender, RoutedEventArgs e)
        {
            tbUtolso.Text = $"Utolsó eladott pékáru: {pekseg!.utolso_eladott_termek()}";
        }

        private void btnSzures_Click(object sender, RoutedEventArgs e)
        {
            if (dpNap.SelectedDate is not DateTime datum)
            {
                MessageBox.Show("Válasszon ki egy napot!", "Szűrés");
                return;
            }
            dgMozgasok.ItemsSource = pekseg!.napi_forgalom(datum.Day);
        }
    }
    ```

    A különbség a Windows Formshoz képest: a `DatePicker` kezdetben **üres** (`SelectedDate == null`), ezért a szűrés előtt ellenőrizni kell, hogy választott-e napot a felhasználó. A `DateTimePicker`-nek viszont mindig van értéke (alapból a mai nap).
