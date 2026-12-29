# Gothic A1 — τι μπορεί να κάνει η γραμματοσειρά

Gothic A1 2.50, google/fonts, commit `d50d12f162efc7bde4ce60f64b03949c56c9f317`.
Ελέγχθηκε 2026-12-29: GSUB/GPOS με fontTools, κάθε feature με shaping σε
HarfBuzz (uharfbuzz).

## Δομή

- Εννέα static TrueType, Thin (250) ως Black (900), ~2,3 MB το καθένα.
- 22.7k glyphs, 1024 upem, με bytecode από το upstream.
- Τα βάρη εκτός Regular/Bold εμφανίζονται και ως «Gothic A1 Light» κ.λπ.

## Κάλυψη

Όλες οι 11.172 συλλαβές Hangul, Latin, Latin Extended, Vietnamese, Ελληνικά μονοτονικά και πολυτονικά, Κυριλλικά, kana.

## OpenType features

| feature | τι κάνει |
|---|---|
| `kern` | πάντα ενεργό (GPOS) |
| `aalt` | εναλλακτικά: fullwidth, κυκλωμένοι/παρενθεμένοι αριθμοί και γράμματα, σύμβολα. Για glyph picker |
| `nalt` | σημειωτικές μορφές (①⑴❶, Ｂ Ⓑ). Αλλάζει τα ψηφία 1–9 και τα λατινικά γράμματα εκτός από A, C, L |

## Σημειώσεις

Δεν υπάρχουν `liga`, `tnum`, `frac`, `ss01`–`ss20` ή `locl`. Τα ψηφία έχουν ήδη σταθερό πλάτος. Τα `aalt`/`nalt` λείπουν από τα Medium και Black (έλεγχος σε Regular και Bold: υπάρχουν).

Το `fontfeatures` του fontconfig φτάνει μόνο σε pango/GTK. Στο web:
`font-feature-settings`. Για όλες τις εφαρμογές, ψήσιμο στο `calt`
(`FONTTUNE_FEATURES`, βλέπε README).
