# Pliant — τι μπορεί να κάνει η γραμματοσειρά

Pliant 1.000, google/fonts, commit `d50d12f162efc7bde4ce60f64b03949c56c9f317`.
Ελέγχθηκε 2026-12-29: GSUB/GPOS με fontTools, κάθε feature με shaping σε
HarfBuzz (uharfbuzz).

## Δομή

- Άξονες `wght` 100–900 και `wdth` 100–125, δύο αρχεία (όρθιο, italic).
- **Η προεπιλεγμένη instance είναι Thin (wght 100).** Pango και browsers ζητούν το βάρος ρητά, άλλα προγράμματα μπορεί να δείξουν Thin.
- 1207 glyphs, 1000 upem, χωρίς TrueType hinting.

## Κάλυψη

Latin, Latin Extended, Vietnamese, Ελληνικά μονοτονικά και πολυτονικά, Κυριλλικά.

## OpenType features

| feature | τι κάνει |
|---|---|
| `kern` `liga` `ccmp` `locl` `mark` | πάντα ενεργά. `liga`: fi fl |
| `locl` | Τουρκικά, Ρουμανικά, Καταλανικά, Ολλανδικά (J́), Βουλγαρικά, Σερβικά, Marshallese |
| `dlig` | ft, tt |
| `ss01` | «Alternate Constructions»: a (και τονισμένα a), ß @ & |
| `zero` | μηδέν που ξεχωρίζει από το Ο |
| `case` | μόνο ο τόνος και τα πολυτονικά σημεία, για ΚΕΦΑΛΑΙΑ |
| `frac` `numr` `dnom` | κλάσματα με οποιαδήποτε ψηφία |
| `sups` | εκθέτες 0–9 |
| `subs` `sinf` | δείκτες 1–9 |
| `ordn` | a o → ª º, «No.» → №. Αλλάζει κάθε a/o |
| `aalt` | ένωση εναλλακτικών, για glyph picker |

## Σημειώσεις

Τα ψηφία είναι μόνο αναλογικά: δεν υπάρχει `tnum`.

Το `fontfeatures` του fontconfig φτάνει μόνο σε pango/GTK. Στο web:
`font-feature-settings`. Για όλες τις εφαρμογές, ψήσιμο στο `calt`
(`FONTTUNE_FEATURES`, βλέπε README).
