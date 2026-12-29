# Pliant — τι μπορεί να κάνει η γραμματοσειρά

Pliant 1.000, google/fonts, commit `d50d12f162efc7bde4ce60f64b03949c56c9f317`.
Ελέγχθηκε 2026-12-29: GSUB/GPOS με fontTools, κάθε feature με shaping σε
HarfBuzz (uharfbuzz).

## Δομή

- Άξονες `wght` 100–900 και `wdth` 100–125, δύο αρχεία (όρθιο, italic).
- **Η προεπιλεγμένη instance είναι Thin (wght 100).** Pango και browsers ζητούν το βάρος ρητά, άλλα προγράμματα μπορεί να δείξουν Thin.
- 1207 glyphs, 1000 upem, χωρίς TrueType hinting.

## Κάλυψη

Latin, Latin Extended (όχι Vietnamese), μονοτονικά Ελληνικά, Κυριλλικά.

Τα πολυτονικά είναι **μόνο μερικά**: λείπουν 66 χαρακτήρες του Greek Extended (όλοι με υπογεγραμμένη ή προσγεγραμμένη, τα ῥ Ῥ και το ᾽). Δεν είναι κατάλληλη για πολυτονικό κείμενο.

## OpenType features

| feature | τι κάνει |
|---|---|
| `kern` `liga` `ccmp` `locl` `mark` | πάντα ενεργά. `liga`: fi fl |
| `locl` | Τουρκικά, Ρουμανικά, Καταλανικά, Ολλανδικά (J́), Βουλγαρικά, Σερβικά, Marshallese |
| `dlig` | ft, tt |
| `ss01` | «Alternate Constructions»: a (και τονισμένα a), ß @ & |
| `zero` | καμία ορατή αλλαγή στην 1.000 (upstream) |
| `case` | μόνο ο τόνος και τα πολυτονικά σημεία, για ΚΕΦΑΛΑΙΑ |
| `frac` `numr` `dnom` | κλάσματα με οποιαδήποτε ψηφία |
| `sups` | 1–9, καμία ορατή αλλαγή (upstream) |
| `subs` `sinf` | 1–9, καμία ορατή αλλαγή (upstream) |
| `ordn` | a/o αμέσως μετά από ψηφίο → ª º (1a, 2o), «No.» → № |
| `aalt` | ένωση εναλλακτικών, για glyph picker |

## Σημειώσεις

Τα ψηφία είναι μόνο αναλογικά: δεν υπάρχει `tnum`. Οι εκθέτες και δείκτες Unicode (¹–⁹, ₁–₉) σχεδιάζονται σαν κανονικά ψηφία (upstream).

Αν το `frac` ψηθεί με `FONTTUNE_FEATURES`, **όλα** τα ψηφία γίνονται μικρά ψηφία κλάσματος.

Το `fontfeatures` του fontconfig φτάνει μόνο σε pango/GTK. Στο web:
`font-feature-settings`. Για όλες τις εφαρμογές, ψήσιμο στο `calt`
(`FONTTUNE_FEATURES`, βλέπε README).
