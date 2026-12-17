# C) Rezsinet – otthoni és kisvállalati hálózat kialakítása

Szimulációs programban (Cisco Packet Tracer) kell felépíteni a terv szerinti hálózatot, és beállítani az eszközöket. A munkát `rezsinet` néven, a program alapértelmezett formátumában (`rezsinet.pkt`) kell menteni.

![A hálózat topológiai terve](adatok/topologia.png)

## A címzési terv

| Eszköz | Interfész (javasolt) | IP-cím | Alhálózati maszk | Alapértelmezett átjáró |
| :--- | :--- | :--- | :--- | :--- |
| **FUZES_RT** | Serial0/0/0 → EGER_RT | 10.0.0.5 | 255.255.255.252 | – |
| | GigabitEthernet0/0 → FUZES_SW | 172.16.10.254 | 255.255.255.0 | – |
| **EGER_RT** | Serial0/0/0 → FUZES_RT | 10.0.0.6 | 255.255.255.252 | – |
| | GigabitEthernet0/1 → EGER_WIFI | 10.0.0.1 | 255.255.255.252 | – |
| | GigabitEthernet0/0 → EGER_SW | 172.16.0.254 | 255.255.255.0 | – |
| **EGER_WIFI** | Internet | 10.0.0.2 | 255.255.255.252 | 10.0.0.1 |
| | LAN | 192.168.100.254 | 255.255.255.0 | – |
| **EGER_SW** | VLAN 1 | 172.16.0.253 | 255.255.255.0 | 172.16.0.254 |
| **SRV** | | 172.16.10.1 | 255.255.255.0 | 172.16.10.254 |
| **PC1** | | 172.16.0.1 | 255.255.255.0 | 172.16.0.254 |
| **PC2** | | 172.16.0.2 | 255.255.255.0 | 172.16.0.254 |
| **Laptop** | | DHCP-kliens | | |

Az interfészek nevét a feladat nem írja elő – a fenti a megoldásban használt kiosztás. A saját hálózatodban a `show ip interface brief` paranccsal ellenőrizd, melyik interfész hová csatlakozik.

!!! info "Alhálózatok"
    A két forgalomirányító közötti és az EGER_RT–EGER_WIFI kapcsolat **/30-as** (255.255.255.252) hálózat: 4 cím, ebből 2 használható – pont egy pont-pont kapcsolathoz elég.

    | Hálózat | Használható címek | Szórási cím |
    | :--- | :--- | :--- |
    | 10.0.0.0/30 | 10.0.0.1 – 10.0.0.2 | 10.0.0.3 |
    | 10.0.0.4/30 | 10.0.0.5 – 10.0.0.6 | 10.0.0.7 |

## 1. Az eszközök elhelyezése és összekötése

??? success "Megoldás"
    | Eszköz | Packet Tracer-típus |
    | :--- | :--- |
    | FUZES_RT, EGER_RT | **1941** forgalomirányító **HWIC-2T** soros modullal (vagy 2911 ugyanezzel a modullal) |
    | FUZES_SW, EGER_SW | **2960** kapcsoló |
    | EGER_WIFI | **WRT300N** vezeték nélküli forgalomirányító (*Wireless Devices*) |
    | SRV | **Server-PT** |
    | PC1, PC2 | **PC-PT** |
    | Laptop | **Laptop-PT**, vezeték nélküli hálózati kártyával (lásd a 14. lépést) |

    **A soros modul beépítése:** kattints a forgalomirányítóra → *Physical* fül → **kapcsold ki** (a főkapcsoló a készülék hátulján) → húzd a `HWIC-2T` modult egy üres foglalatba → kapcsold vissza. Bekapcsolt eszközbe nem lehet modult tenni!

    **A kábelek:**

    - FUZES_RT – EGER_RT: **Serial DCE** kábel (a soros portok között).
    - Forgalomirányító – kapcsoló, kapcsoló – számítógép: **Copper Straight-Through** (egyenes) kábel.
    - EGER_RT – EGER_WIFI: egyenes kábel, a WRT300N **Internet** portjára (a feladat ezt kifejezetten kéri).

    A feladat szerint a **Display Name** (az ábrán látható név) is egyezzen a tervvel: az eszközre kattintva a *Config* fülön állítható.

!!! tip "Soros kapcsolat és órajel"
    A soros kapcsolat egyik vége a **DCE**, ez adja az órajelet. A Packet Tracer újabb változatai az órajelet automatikusan beállítják. Ha a soros kapcsolat mégsem jön fel, nézd meg a `show controllers serial 0/0/0` paranccsal, melyik oldal a DCE, és ott add ki az interfészen: `clock rate 64000`.

## 2–3. A forgalomirányítók: állomásnév és IP-címek

A forgalomirányítók és a kapcsolók állomásnevét a CLI-ben, a `hostname` paranccsal kell beállítani (a vezeték nélküli forgalomirányítónál nem kell). Az interfészeket a `no shutdown` kapcsolja be – enélkül a cím hiába van beállítva.

??? success "Megoldás – FUZES_RT"
    ```text
    Router> enable
    Router# configure terminal
    Router(config)# hostname FUZES_RT
    FUZES_RT(config)# interface gigabitEthernet 0/0
    FUZES_RT(config-if)# ip address 172.16.10.254 255.255.255.0
    FUZES_RT(config-if)# no shutdown
    FUZES_RT(config-if)# exit
    FUZES_RT(config)# interface serial 0/0/0
    FUZES_RT(config-if)# ip address 10.0.0.5 255.255.255.252
    FUZES_RT(config-if)# no shutdown
    FUZES_RT(config-if)# exit
    ```

??? success "Megoldás – EGER_RT"
    ```text
    Router> enable
    Router# configure terminal
    Router(config)# hostname EGER_RT
    EGER_RT(config)# interface serial 0/0/0
    EGER_RT(config-if)# ip address 10.0.0.6 255.255.255.252
    EGER_RT(config-if)# no shutdown
    EGER_RT(config-if)# exit
    EGER_RT(config)# interface gigabitEthernet 0/1
    EGER_RT(config-if)# ip address 10.0.0.1 255.255.255.252
    EGER_RT(config-if)# no shutdown
    EGER_RT(config-if)# exit
    EGER_RT(config)# interface gigabitEthernet 0/0
    EGER_RT(config-if)# ip address 172.16.0.254 255.255.255.0
    EGER_RT(config-if)# no shutdown
    EGER_RT(config-if)# exit
    ```

??? success "Megoldás – FUZES_SW (csak az állomásnév)"
    ```text
    Switch> enable
    Switch# configure terminal
    Switch(config)# hostname FUZES_SW
    FUZES_SW(config)# end
    ```

## 4–6. Az EGER_SW kapcsoló

A kapcsolónak a felügyelethez kap IP-címet: ezt a **VLAN 1** virtuális interfészén kell beállítani, az átjárót pedig az `ip default-gateway` paranccsal. Ezután jön a távoli (telnet) elérés jelszava és a privilegizált mód jelszava.

??? success "Megoldás – EGER_SW"
    ```text
    Switch> enable
    Switch# configure terminal
    Switch(config)# hostname EGER_SW
    EGER_SW(config)# interface vlan 1
    EGER_SW(config-if)# ip address 172.16.0.253 255.255.255.0
    EGER_SW(config-if)# no shutdown
    EGER_SW(config-if)# exit
    EGER_SW(config)# ip default-gateway 172.16.0.254
    EGER_SW(config)# enable secret class
    EGER_SW(config)# line vty 0 15
    EGER_SW(config-line)# password rezsi
    EGER_SW(config-line)# login
    EGER_SW(config-line)# transport input telnet
    EGER_SW(config-line)# exit
    ```

    | Parancs | Jelentése |
    | :--- | :--- |
    | `interface vlan 1` | a kapcsoló felügyeleti (virtuális) interfésze |
    | `ip default-gateway` | a kapcsoló alapértelmezett átjárója – enélkül más hálózatból nem érhető el |
    | `enable secret class` | a privilegizált (`#`) mód jelszava, titkosítva tárolva |
    | `line vty 0 15` | a távoli (virtuális terminál) vonalak |
    | `password rezsi` + `login` | a belépéskor kért jelszó – a `login` nélkül nem kér jelszót |
    | `transport input telnet` | a vonalakon telnetkapcsolat engedélyezett |

!!! warning "`enable secret` vagy `enable password`?"
    Mindkettő a privilegizált módot védi, de az `enable password` **olvasható** formában kerül a konfigurációba, az `enable secret` titkosítva. Ha mindkettő be van állítva, az `enable secret` érvényes. Használd az `enable secret`-et.

## 7. A szerver és az asztali gépek

??? success "Megoldás"
    Kattints a gépre → *Desktop* fül → **IP Configuration** → *Static*:

    | | IPv4 Address | Subnet Mask | Default Gateway | DNS Server |
    | :--- | :--- | :--- | :--- | :--- |
    | SRV | 172.16.10.1 | 255.255.255.0 | 172.16.10.254 | 8.8.8.8 |
    | PC1 | 172.16.0.1 | 255.255.255.0 | 172.16.0.254 | 8.8.8.8 |
    | PC2 | 172.16.0.2 | 255.255.255.0 | 172.16.0.254 | 8.8.8.8 |

    Az alapértelmezett átjáró mindig a gép saját hálózatában lévő forgalomirányító-interfész címe.

## 8–11. Az alapértelmezett útvonalak

A feladatlap a 8–9. lépésben megadja a parancsokat, a 10–11. lépés ugyanezt kéri szövegesen: ha a két parancsot kiadtad, mindkét pár teljesül.

??? success "Megoldás"
    ```text
    FUZES_RT(config)# ip route 0.0.0.0 0.0.0.0 10.0.0.6
    ```

    ```text
    EGER_RT(config)# ip route 0.0.0.0 0.0.0.0 10.0.0.5
    ```

    A `0.0.0.0 0.0.0.0` hálózat–maszk pár **minden** címre illeszkedik: ha a forgalomirányító nem talál pontosabb útvonalat, ide küldi a csomagot (a következő ugrás a szomszéd forgalomirányító soros interfésze). Így a FUZES_RT a 172.16.0.0/24 felé, az EGER_RT a 172.16.10.0/24 felé küldi a csomagokat a soros kapcsolaton.

!!! question "Gondolkodtató: mi történik, ha PC1 a 8.8.8.8-at pingeli?"
    Ezt a címet egyik forgalomirányító sem ismeri, ezért mindkettő az alapértelmezett útvonalán küldi tovább – vagyis **egymásnak**. A csomag a két forgalomirányító között pattog, amíg az élettartama (TTL) el nem fogy, a ping pedig sikertelen lesz. A valóságban az egyik forgalomirányító alapértelmezett útvonala az internetszolgáltató felé mutatna.

## 12–13. Az EGER_WIFI vezeték nélküli forgalomirányító

A WRT300N a böngészős kezelőfelülethez hasonló **GUI** fülön állítható. Minden lapon a beállítások után kattints az alul lévő **Save Settings** gombra!

??? success "Megoldás"
    **Setup → Basic Setup**

    | Beállítás | Érték |
    | :--- | :--- |
    | Internet Connection Type | **Static IP** |
    | Internet IP Address | 10.0.0.2 |
    | Subnet Mask | 255.255.255.252 |
    | Default Gateway | 10.0.0.1 |
    | DNS 1 | 8.8.8.8 |
    | Router IP – IP Address | **192.168.100.254** |
    | Router IP – Subnet Mask | 255.255.255.0 |
    | DHCP Server | **Enabled** |
    | Start IP Address | 192.168.100.**100** |
    | Maximum number of Users | 50 |

    Így a DHCP a 192.168.100.100–192.168.100.149 címeket osztja ki, a vezeték nélküli forgalomirányító saját címe (a kliensek átjárója) a 192.168.100.254.

    **Wireless → Basic Wireless Settings**

    | Beállítás | Érték |
    | :--- | :--- |
    | Network Name (SSID) | **EGER_WIFI** |

    **Wireless → Wireless Security**

    | Beállítás | Érték |
    | :--- | :--- |
    | Security Mode | **WPA2 Personal** |
    | Encryption | AES |
    | Passphrase | **abcd1234** |

!!! info "Miért éri el a laptop a szervert, ha a 192.168.100.0 hálózatot egyik forgalomirányító sem ismeri?"
    A SOHO-forgalomirányító **címfordítást** (NAT) végez: a belső hálózatból kimenő csomagok feladójaként a saját internetoldali címét (10.0.0.2) írja be. A forgalomirányítók ezt a címet már ismerik (a 10.0.0.0/30 az EGER_RT-hez közvetlenül kapcsolódik), így a válasz visszatalál. Pont így működik egy otthoni hálózat is.

## 14. A laptop csatlakoztatása

??? success "Megoldás"
    1. Kattints a laptopra → *Physical* fül → **kapcsold ki**.
    2. Húzd ki a gyári vezetékes kártyát (`PT-LAPTOP-NM-1CFE`) a modulhelyről a modullistára, és tedd a helyére a **WPC300N** vezeték nélküli kártyát. Kapcsold vissza.
    3. *Config* fül → **Wireless0**: SSID: `EGER_WIFI`, Authentication: **WPA2-PSK**, PSK Pass Phrase: `abcd1234`, IP Configuration: **DHCP**.

    (Ugyanez a *Desktop* fül **PC Wireless** alkalmazásában is elvégezhető: *Connect* → a hálózat kiválasztása → a jelszó megadása.)

    Ha minden rendben van, a laptop és a vezeték nélküli forgalomirányító között megjelenik a hullámos kapcsolatjel, és a laptop kap egy 192.168.100.x címet.

## 15. A konfiguráció mentése

A futó konfiguráció (*running-config*) a memóriában van, újraindításkor elveszik. Az indító konfigurációba (*startup-config*) mentve az eszköz bekapcsoláskor automatikusan betölti.

??? success "Megoldás – mindhárom eszközön (EGER_SW, FUZES_RT, EGER_RT)"
    ```text
    EGER_SW(config)# end
    EGER_SW# copy running-config startup-config
    Destination filename [startup-config]?
    Building configuration...
    [OK]
    ```

    A `Destination filename` kérdésnél csak ++enter++-t kell nyomni. Rövidebben: `write memory` (vagy `wr`).

    A végén a Packet Tracer-fájlt is mentsd: *File → Save As* → `rezsinet.pkt` a vizsgakönyvtárba.

## Ellenőrzés

Beadás előtt érdemes végigpróbálni a kapcsolatokat. Az első ping egy-két csomagja időtúllépéssel elveszhet – ez a címfeloldás (ARP) miatt van, nem hiba.

| Honnan | Mit | Elvárt eredmény |
| :--- | :--- | :--- |
| FUZES_RT, EGER_RT | `show ip interface brief` | a használt interfészek `up` / `up` állapotúak |
| EGER_RT | `show ip route` | `S* 0.0.0.0/0 [1/0] via 10.0.0.5` |
| PC1 | `ping 172.16.10.1` | válasz érkezik a szervertől |
| PC2 | `ping 172.16.0.253` | válasz érkezik a kapcsolótól |
| Laptop | `ipconfig` | 192.168.100.x cím, átjáró: 192.168.100.254 |
| Laptop | `ping 172.16.10.1` | válasz érkezik a szervertől |
| PC1 | `telnet 172.16.0.253` | jelszókérés (`rezsi`), majd `enable` után újabb (`class`) |
| EGER_SW | `show startup-config` | benne van a hostname, a VLAN 1 címe és a jelszavak |

??? success "A telnetes belépés PC1-ről"
    ```text
    C:\>telnet 172.16.0.253
    Trying 172.16.0.253 ...Open

    User Access Verification

    Password:
    EGER_SW>enable
    Password:
    EGER_SW#
    ```

    A jelszavak beírás közben nem látszanak. Ha a telnet nem kér jelszót, kimaradt a `login` parancs; ha a *Password required, but none set* üzenet jelenik meg, a `password` parancs hiányzik. Ha a kapcsolat létre sem jön, ellenőrizd a kapcsoló VLAN 1 interfészének címét és állapotát (`show ip interface brief`).

## Ellenőrzőlista beadás előtt

- [ ] A fájl neve `rezsinet.pkt`, és a vizsgakönyvtárban van.
- [ ] Az állomásnevek: FUZES_RT, EGER_RT, FUZES_SW, EGER_SW.
- [ ] Minden interfész be van kapcsolva (`no shutdown`), a soros kapcsolat is él.
- [ ] Az EGER_SW-n: VLAN 1 cím, átjáró, telnetjelszó (`rezsi`), `enable secret` (`class`).
- [ ] Mindkét forgalomirányítón van alapértelmezett útvonal.
- [ ] A laptop a WPA2-vel védett EGER_WIFI hálózathoz csatlakozik, és DHCP-vel kap címet.
- [ ] A három eszköz konfigurációja el van mentve (`copy running-config startup-config`).
