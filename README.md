# ttf-gothic-a1-hinted

[Gothic A1](https://fonts.google.com/specimen/Gothic+A1) (OFL), ρυθμισμένη με το
[fonttune](https://github.com/gaou-piou/fonttune). Προαιρετικά patched με Nerd
Fonts. Τα χαρακτηριστικά της γραμματοσειράς είναι στο `FEATURES.md`.

Κορεατική sans-serif με εννέα static βάρη, από Thin ως Black. Χωρίς italic.

## Εγκατάσταση

    makepkg -si              # ρωτάει, όταν τρέχει από τερματικό
    makepkg -si </dev/null   # δεν ρωτάει: μόνο προεπιλογές

Επιλογές: `NERD_PATCH`, `WEIGHTS` (βλέπε την κεφαλίδα του `PKGBUILD`).

## Ρυθμίσεις fonttune

Κάθε ερώτηση του fonttune απαντιέται και από πριν ως `FONTTUNE_<KEY>` (π.χ.
`FONTTUNE_HINT=natural`). Οι τελικές επιλογές γράφονται στο
`/usr/share/doc/ttf-gothic-a1-hinted/fonttune.toml`.

Με `FONTTUNE_FEATURES=fonts.conf` ψήνονται στο `calt` τα features που είναι ενεργά
στο `<match>` της οικογένειας `Gothic A1` του `~/.config/fontconfig/fonts.conf`
(άλλο αρχείο: `GA_FONTS_CONF`), ώστε να τα βλέπουν και Chromium, Electron,
Firefox και Qt.

Αν το build έκανε hinting, για να ισχύσει το bytecode:

    sudo ln -s /usr/share/fontconfig/conf.avail/80-ttf-gothic-a1-hinted.conf /etc/fonts/conf.d/
    fc-cache -f
