# M PLUS 1p — τι μπορεί να κάνει η γραμματοσειρά

M PLUS 1p 1.062, google/fonts, commit `d50d12f162efc7bde4ce60f64b03949c56c9f317`.
Ελέγχθηκε 2026-12-29: GSUB/GPOS με fontTools, κάθε feature με shaping σε
HarfBuzz (uharfbuzz).

## Δομή

- Επτά static TrueType: Thin, Light, Regular, Medium, Bold, ExtraBold, Black (usWeightClass του Thin: 250).
- 8676 glyphs, 1000 upem, με bytecode από το upstream.
- Family «M PLUS 1p» (typographic). Τα βάρη εκτός Regular/Bold εμφανίζονται και ως «M PLUS 1p Light» κ.λπ.

## Κάλυψη

Latin, Latin Extended, Vietnamese, Ελληνικά μονοτονικά και πολυτονικά, Κυριλλικά, Εβραϊκά, kana, ~5000 kanji.

## OpenType features

| feature | τι κάνει |
|---|---|
| `kern` `liga` `ccmp` `mark` `mkmk` | πάντα ενεργά. `liga`: ff fi fl ffi ffl |
| `ccmp` | σύνθεση τόνων και dakuten/handakuten (か + ゚) |
| `vert` | μορφές κάθετης γραφής (162 glyphs), μόνο για κάθετο κείμενο |

## Σημειώσεις

Δεν υπάρχουν προαιρετικά features για Latin/Greek. Τα ψηφία έχουν σταθερό πλάτος μέσα σε κάθε βάρος (600 στο Thin έως 660 στο Black).

Το `fontfeatures` του fontconfig φτάνει μόνο σε pango/GTK. Στο web:
`font-feature-settings`. Για όλες τις εφαρμογές, ψήσιμο στο `calt`
(`FONTTUNE_FEATURES`, βλέπε README).
