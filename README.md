# ttf-mplus-1p-hinted

[M PLUS 1p](https://fonts.google.com/specimen/M+PLUS+1p) (OFL), ρυθμισμένη με το
[fonttune](https://github.com/gaou-piou/fonttune). Προαιρετικά patched με Nerd
Fonts. Τα χαρακτηριστικά της γραμματοσειράς είναι στο `FEATURES.md`.

Ιαπωνική gothic με επτά static βάρη, από Thin ως Black. Χωρίς italic.

## Εγκατάσταση

    makepkg -si              # ρωτάει, όταν τρέχει από τερματικό
    makepkg -si </dev/null   # δεν ρωτάει: μόνο προεπιλογές

Επιλογές: `NERD_PATCH`, `WEIGHTS` (βλέπε την κεφαλίδα του `PKGBUILD`).

Τα `ttfautohint` και `python-skia-pathops` (makedepends) υπάρχουν μόνο στο AUR:
χρειάζεται AUR helper ή να εγκατασταθούν πρώτα.

## Ρυθμίσεις fonttune

Με τις προεπιλογές τα αρχεία των γραμματοσειρών μένουν όπως του upstream.
Hinting και features ενεργοποιούνται με τις `FONTTUNE_*`.

Κάθε ερώτηση του fonttune απαντιέται και από πριν ως `FONTTUNE_<KEY>` (π.χ.
`FONTTUNE_HINT=natural`). Οι τελικές επιλογές γράφονται στο
`/usr/share/doc/ttf-mplus-1p-hinted/fonttune.toml`.

Με `FONTTUNE_FEATURES=fonts.conf` ψήνονται στο `calt` τα features που είναι ενεργά
στο `<match>` της οικογένειας `M PLUS 1p` του `~/.config/fontconfig/fonts.conf`
(άλλο αρχείο: `MP_FONTS_CONF`), ώστε να τα βλέπουν και Chromium, Electron,
Firefox και Qt. Το αρχείο πρέπει να υπάρχει, αλλιώς το build σταματά.

Αν το build έκανε hinting, για να ισχύσει το bytecode:

    sudo ln -s /usr/share/fontconfig/conf.avail/80-ttf-mplus-1p-hinted.conf /etc/fonts/conf.d/
    fc-cache -f
