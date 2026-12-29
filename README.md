# ttf-comfortaa-hinted

[Comfortaa](https://fonts.google.com/specimen/Comfortaa) (OFL), ρυθμισμένη με το
[fonttune](https://github.com/gaou-piou/fonttune). Προαιρετικά patched με Nerd
Fonts. Τα χαρακτηριστικά της γραμματοσειράς είναι στο `FEATURES.md`.

Στρογγυλεμένη γεωμετρική sans για τίτλους, ένας άξονας `wght` 300–700. Χωρίς italic.

## Εγκατάσταση

    makepkg -si              # ρωτάει, όταν τρέχει από τερματικό
    makepkg -si </dev/null   # δεν ρωτάει: μόνο προεπιλογές

Επιλογές: `NERD_PATCH`, `CF_VARIANT`, `STATIC_WEIGHTS` (βλέπε την κεφαλίδα του `PKGBUILD`).

Τα `ttfautohint` και `python-skia-pathops` (makedepends) υπάρχουν μόνο στο AUR:
χρειάζεται AUR helper ή να εγκατασταθούν πρώτα.

## Variable ή static

Από προεπιλογή εγκαθίστανται οι variable γραμματοσειρές του upstream. Το
fonttune δεν κάνει hinting σε variable. Για hinting διάλεξε static:

    CF_VARIANT=static makepkg -si

## Ρυθμίσεις fonttune

Με τις προεπιλογές τα αρχεία των γραμματοσειρών μένουν όπως του upstream.
Hinting και features ενεργοποιούνται με τις `FONTTUNE_*`.

Κάθε ερώτηση του fonttune απαντιέται και από πριν ως `FONTTUNE_<KEY>` (π.χ.
`FONTTUNE_HINT=natural`). Οι τελικές επιλογές γράφονται στο
`/usr/share/doc/ttf-comfortaa-hinted/fonttune.toml`.

Με `FONTTUNE_FEATURES=fonts.conf` ψήνονται στο `calt` τα features που είναι ενεργά
στο `<match>` της οικογένειας `Comfortaa` του `~/.config/fontconfig/fonts.conf`
(άλλο αρχείο: `CF_FONTS_CONF`), ώστε να τα βλέπουν και Chromium, Electron,
Firefox και Qt. Το αρχείο πρέπει να υπάρχει, αλλιώς το build σταματά.

Αν το build έκανε hinting, για να ισχύσει το bytecode:

    sudo ln -s /usr/share/fontconfig/conf.avail/80-ttf-comfortaa-hinted.conf /etc/fonts/conf.d/
    fc-cache -f
