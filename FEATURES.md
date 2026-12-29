# Comfortaa — τι μπορεί να κάνει η γραμματοσειρά

Comfortaa 3.105, google/fonts, commit `d50d12f162efc7bde4ce60f64b03949c56c9f317`.
Ελέγχθηκε 2026-12-29: GSUB/GPOS με fontTools, κάθε feature με shaping σε
HarfBuzz (uharfbuzz).

## Δομή

- Άξονας `wght` 300–700 (προεπιλογή 400). Named instances: Light, Regular, Medium, SemiBold, Bold.
- 874 glyphs, 1000 upem, χωρίς TrueType hinting.

## Κάλυψη

Latin, Latin Extended, Vietnamese, μονοτονικά Ελληνικά (χωρίς πολυτονικά), Κυριλλικά.

## OpenType features

| feature | τι κάνει |
|---|---|
| `kern` `liga` `ccmp` `locl` `mark` `mkmk` | πάντα ενεργά. `liga`: ff fi fl ffi ffl |
| `locl` | Τουρκικά (i), Ρουμανικά (Ș Ț), Καταλανικά (l·l) |
| `ss01`, `salt` | εναλλακτικό κυριλλικό г |
| `frac` | μόνο έτοιμα κλάσματα: 1/8 1/4 1/2 3/8 3/4 5/8 7/8 |
| `sups` | ¹ ² ³ ⁴ (μόνο 1–4) |
| `numr` `dnom` | ελλιπή (numr 5, 7· dnom 8) |
| `ordn` | a/o αμέσως μετά από ψηφίο → ª º (1a, 2o), «No.» → № |
| `aalt` | ένωση εναλλακτικών, για glyph picker |

## Σημειώσεις

Τα ψηφία είναι μόνο αναλογικά: δεν υπάρχει `tnum`.

Το `fontfeatures` του fontconfig φτάνει μόνο σε pango/GTK. Στο web:
`font-feature-settings`. Για όλες τις εφαρμογές, ψήσιμο στο `calt`
(`FONTTUNE_FEATURES`, βλέπε README).
