# CDE Modern: Aurorae-Fensterdekorationen für KDE Plasma

Moderne Interpretation des klassischen CDE-Fensterrahmens (Common Desktop Environment) als SVG-basiertes Aurorae-Theme für KDE Plasma 6.

![Vorschau](preview.png)

## Merkmale

- Rahmen mit dezenten 1-px-Kanten statt dicker Motif-Bevels, außen eine dunkle Haarlinie
- Eingelassene Titelmulde mit zentriertem Titel
- Erhabene Buttons im CDE-Stil: kleines Quadrat (Minimieren), großes Quadrat (Maximieren), eingelassenes Quadrat (Wiederherstellen)
- Schließen-Button mit geprägtem ×, beim Hover rot
- Hover- und Pressed-Zustände, Buttons sinken beim Klick ein
- Keine Schatten, keine Rundungen
- Komplett generiert aus einem Python-Skript, Farben und Maße frei anpassbar

## Varianten

| Theme | Aktiv | Inaktiv |
|---|---|---|
| CDE-Modern-Classic | Altrosa `#8f4f6e` | Graublau `#a9aebd` |
| CDE-Modern-Slate | Blau `#2f5f8f` | Hellgrau `#bcc2cb` |
| CDE-Modern-Desert | Sand `#8a6a49` | Beige `#cbc2b2` |
| CDE-Modern-Charcoal | Schiefer `#4d5866` | Dunkelgrau `#33383f` |

## Voraussetzungen

- KDE Plasma 6 mit KWin (erstellt für Fedora 45)
- Für das Neugenerieren: Python 3 (keine weiteren Module nötig)
- Für die Vorschau (optional): `rsvg-convert` und Pillow

## Installation

```bash
tar xzf cde-modern-aurorae.tar.gz
cd cde-modern-aurorae
./install.sh
```

Die Themes landen in `~/.local/share/aurorae/themes/`.

Danach auswählen unter **Systemeinstellungen → Farben & Designs → Fensterdekorationen**.

Manuell geht es auch:

```bash
mkdir -p ~/.local/share/aurorae/themes
cp -r build/CDE-Modern-* ~/.local/share/aurorae/themes/
```

## Deinstallation

```bash
rm -rf ~/.local/share/aurorae/themes/CDE-Modern-*
```

Vorher in den Systemeinstellungen eine andere Dekoration (z. B. Breeze) auswählen.

## Anpassen

Alle Werte stehen oben in `gen.py`:

- `PALETTES`: Name, Anzeigename, Rahmenfarbe aktiv/inaktiv, Textfarbe aktiv/inaktiv, Hover-Farbe des Schließen-Buttons
- `B`: Rahmenbreite in px (Standard 6)
- `TH`: Titel- und Buttonhöhe in px (Standard 22)
- `TB`: Abstand zwischen Titel und Fensterinhalt (Standard 2)

Eigene Variante hinzufügen:

```python
("CDE-Modern-Forest", "CDE Modern Forest", "#3f6b4f", "#b8c2b9", "#ffffff", "#26302a", "#b03a2e"),
```

Neu bauen und installieren:

```bash
python3 gen.py
python3 preview.py   # optional, erzeugt preview.png
./install.sh
```

Nach Änderungen an einem bereits aktiven Theme kurz eine andere Dekoration wählen und wieder zurückwechseln, damit KWin neu lädt.

## Aufbau

```
cde-modern-aurorae/
├── gen.py            Generator für alle Themes
├── install.sh        Kopiert die Themes nach ~/.local/share/aurorae/themes
├── preview.png       Vorschau aller Varianten
└── build/
    └── CDE-Modern-<Variante>/
        ├── metadata.desktop      Theme-Metadaten
        ├── CDE-Modern-<Variante>rc   Layout und Textfarben
        ├── decoration.svg        Rahmen (aktiv und inaktiv)
        └── *.svg                 Buttons
```

Buttons: `close`, `minimize`, `maximize`, `restore`, `shade`, `alldesktops`, `keepabove`, `keepbelow`, `help`.

Jedes Button-SVG enthält die Zustände `active`, `hover`, `pressed`, `deactivated` jeweils auch als `-inactive`.

## Bekannte Einschränkungen

- **Menü-Button:** Aurorae zeichnet für den Fenstermenü-Button immer das Programm-Icon. Der klassische CDE-Menübalken ist damit nicht möglich.
- **Eckgriffe:** Die typischen CDE-Ecksegmente mit Rillen lassen sich in Aurorae-SVG nicht sauber abbilden, da die Kanten gestreckt werden. Das ginge nur mit einer eigenen Dekoration in C++ (KDecoration).
- **Akzentfarbe:** Die Farben sind fest im SVG. Die Plasma-Akzentfarbe wird nicht übernommen.
- **Metadaten:** SVG-basierte Aurorae-Themes unterstützen nur `metadata.desktop`, kein `metadata.json`.

## Lizenz

GPL-3.0-or-later
