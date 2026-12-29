# ttf-pliant-hinted

[Pliant](https://fonts.google.com/specimen/Pliant) (OFL), ρυθμισμένη με το
[fonttune](https://github.com/gaou-piou/fonttune). Προαιρετικά patched με Nerd
Fonts. Τα χαρακτηριστικά της γραμματοσειράς είναι στο `FEATURES.md`.

Sans-serif με άξονες `wght` 100–900 και `wdth` 100–125, όρθια και italic.

## Εγκατάσταση

    makepkg -si              # ρωτάει, όταν τρέχει από τερματικό
    makepkg -si </dev/null   # δεν ρωτάει: μόνο προεπιλογές

Επιλογές: `NERD_PATCH`, `PL_VARIANT`, `STATIC_WEIGHTS`, `STATIC_WIDTHS`, `STATIC_ITALIC` (βλέπε την κεφαλίδα του `PKGBUILD`).

Τα `ttfautohint` και `python-skia-pathops` (makedepends) υπάρχουν μόνο στο AUR:
χρειάζεται AUR helper ή να εγκατασταθούν πρώτα.

## Variable ή static

Από προεπιλογή εγκαθίστανται οι variable γραμματοσειρές του upstream. Το
fonttune δεν κάνει hinting σε variable. Για hinting διάλεξε static:

    PL_VARIANT=static makepkg -si

Με `STATIC_WIDTHS="100 125"` το 125 γίνεται η οικογένεια «Pliant Expanded». Στο
pango/GTK γράφεται με κόμμα (`Pliant Expanded, 11`), αλλιώς το «Expanded»
διαβάζεται ως stretch.

## Ρυθμίσεις fonttune

Με τις προεπιλογές τα αρχεία των γραμματοσειρών μένουν όπως του upstream.
Hinting και features ενεργοποιούνται με τις `FONTTUNE_*`.

Κάθε ερώτηση του fonttune απαντιέται και από πριν ως `FONTTUNE_<KEY>` (π.χ.
`FONTTUNE_HINT=natural`). Οι τελικές επιλογές γράφονται στο
`/usr/share/doc/ttf-pliant-hinted/fonttune.toml`.

Με `FONTTUNE_FEATURES=fonts.conf` ψήνονται στο `calt` τα features που είναι ενεργά
στο `<match>` της οικογένειας `Pliant` του `~/.config/fontconfig/fonts.conf`
(άλλο αρχείο: `PL_FONTS_CONF`), ώστε να τα βλέπουν και Chromium, Electron,
Firefox και Qt. Το αρχείο πρέπει να υπάρχει, αλλιώς το build σταματά.

Αν το build έκανε hinting, για να ισχύσει το bytecode:

    sudo ln -s /usr/share/fontconfig/conf.avail/80-ttf-pliant-hinted.conf /etc/fonts/conf.d/
    fc-cache -f
