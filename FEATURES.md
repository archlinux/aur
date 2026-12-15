# Ysabeau Infant — τι μπορεί να κάνει η γραμματοσειρά

Ελέγχθηκε 2026-12-15 στα `YsabeauInfant[wght].ttf` και
`YsabeauInfant-Italic[wght].ttf` από `google/fonts` commit
`18d9634b309b4aefbb664f9e4d744556b890a960` (`ofl/ysabeauinfant`, έκδοση 2.002,
name table: `Version 2.002; featfreeze: ss01,ss02,lnum`) με fontTools 4.69.1,
HarfBuzz 0.57.0 και fonttune. Σχεδιαστής: Christian Thalmann (Catharsis Fonts).

## Δομή

| | Upright | Italic |
|---|---|---|
| Άξονες | `wght` 1–1000, default **700** | `wght` 1–1000, default **700** |
| Οικογένεια | `Ysabeau Infant` | `Ysabeau Infant` (πλάγιο style, `italicAngle` −12°) |
| Glyphs / cmap | 1878 / 1012 | 1364 / 1010 |
| `usWeightClass` default | 700 (Bold) | 700 (Bold Italic) |
| Πίνακες | GDEF GPOS GSUB HVAR MVAR OS/2 STAT avar cmap fvar gasp glyf gvar head hhea hmtx loca maxp name post prep | ίδιοι |
| Μετρικά | typo 1054/−289/0, win 1056/311, x-height 421, cap 658, upm 1000 | ίδια |
| Hinting upstream | όχι (`fpgm`/`cvt` απουσιάζουν, `prep` χωρίς εντολές, 0 glyph instructions) | όχι |
| `gasp` | `65535:15` | `65535:15` |

Named instances και στα δύο: Thin 100, ExtraLight 200, Light 300, Regular 400,
Medium 500, SemiBold 600, Bold 700, ExtraBold 800, Black 900. Το `STAT` έχει
άξονες `wght` και `ital`. Αν και το default instance είναι Bold, Pango και οι
browsers διαβάζουν το `wght` από το ζητούμενο βάρος και το italic από το
ξεχωριστό αρχείο, άρα δεν χρειάζεται `fontvariations` rule. Το Italic έχει
ελαφρώς διαφορετικό `.notdef`/cmap (1010 έναντι 1012).

## Κάλυψη

| Μπλοκ | Upright | Italic |
|---|---|---|
| Latin-1 (U+0020–007E) | 95/95 | 95/95 |
| Latin-1 Supplement | 95/96 | 95/96 |
| Latin Extended-A | 128/128 | 128/128 |
| Latin Extended-B | 48/208 | 48/208 |
| Greek (U+0370–03FF) | 77/144 | 77/144 |
| Greek Extended (πολυτονικά) | **0/256** | **0/256** |
| Cyrillic (U+0400–04FF) | 222/256 | 221/256 |
| Vietnamese | 90/112 | 90/112 |

Scripts GSUB: `DFLT`, `cyrl`, `grek`, `latn` (το Italic δηλώνει μόνο `DFLT`,
`cyrl`, `latn`). GPOS: `DFLT`, `cyrl`, `grek`, `latn` (Italic `grek` μόνο `kern`).
Το `locl` έχει γλώσσες για `AZE CAT CRT KAZ MOL NLD PLK ROM TAT TRK` στο
latn, `BGR BSH CHU MKD SRB` στο cyrl, `ELL` στο grek. Δεν υπάρχουν πολυτονικά
Ελληνικά· τα Ελληνικά περνούν από βασικό `grek`/`DFLT`.

## Το Google Fonts «Infant» είναι παγωμένα

Το `cmap` δεν δείχνει στα κανονικά glyphs: το `featfreeze` έχει βάλει τα
Infant σχήματα στο `cmap` και έχει αφαιρέσει αντίστοιχους κανόνες από τα
features:

- Upright: `a → a.ss01`, `g → g.ss01`, `l → l.ss01`, `y → y.ss01`,
  `Д/д → uni0414.ss01/uni0434.ss01`, `Л/л → uni041B.ss01/uni043B.ss01`.
- Italic: `g → g.ss01`, `Д → uni0414.ss01`, `Л → uni041B.ss01`,
  `Q → Q.ss01` (το Italic έχει single-storey a, script y και tailed l από τον
  σχεδιασμό του, άρα δεν χρειάζονται `.ss01`).
- Ψηφία: `0–9 → zero.lf…nine.lf` (lining, proportional) και στα δύο.

Γι' αυτό το `lnum` δεν αλλάζει τίποτα (είναι ήδη εφαρμοσμένο στο `cmap`), και
τα features που περιμένουν τα παλιά glyph names (`zero`, `one`, …) χάνουν τα
ψηφία (βλέπε παρακάτω).

## GSUB/GPOS features που υπάρχουν

Upright: `aalt c2sc calt case ccmp dlig dnom frac hlig liga lnum locl numr
ordn sinf smcp ss01 ss02 ss03 ss09 ss10 ss11 subs sups zero`.
Italic: τα ίδια **χωρίς `smcp`, `ss01`, `ss02`**· το `c2sc` έχει μόνο 13
currency glyphs. GPOS και στα δύο: `kern mark mkmk` (για latn/cyrl/DFLT· το
Italic grek μόνο `kern`). Δεν υπάρχουν `pnum`, `tnum`, `onum`, `ss04`–`ss08`,
`cvXX`, `swsh`, `salt`, `vert`, `rvrn`.

### Ενεργά από προεπιλογή (HarfBuzz)

- `ccmp`, `locl`, `kern`, `mark`, `mkmk`.
- `calt`: contextual `Q.long` / `Q.superlong` πριν από φωνήεντα/`r`/`i`
  (`QO`, `QA`, `Qu` → `Q.long`), `R.short`, `T.short`, `ß` σε
  `germandbls.calt`, `hyphen.case`, ελληνική άνω τελεία. Στο Italic ισχύουν οι
  ίδιοι κανόνες με τα δικά του glyphs.
- `liga`: `fi`, `ff`, `ffi`, `ft`, `fj`, `fb`, `fh`, `fk`, `longs…` και
  ολλανδικά `IJ`/`ij`. **Quirk lambda του cmap:** στο upright τα `fl` και `ffl`
  δεν λιγατοποιούνται (`f` + `l.ss01`, `f_f.liga` + `l.ss01`), γιατί οι κανόνες
  του `liga` περιμένουν `l`, όχι `l.ss01`· στο Italic (`fl`, `ffl`) δουλεύουν
  κανονικά.

### Προαιρετικά, ασφαλή για κείμενο

- `zero`: slashed μηδέν (`0 → zero.lf.zero`). Δουλεύει σε upright και italic.
- `case`: 116 substitutions (upright) / 105 (italic): παρενθέσεις, αγκύλες,
  `+ - = < > @ # % ~`, copyright, guillemets, tonos και άλλα στο ύψος
  κεφαλαίων· χρήσιμο για ΚΕΦΑΛΑΙΑ κείμενα, σε πεζά φαίνονται ψηλά.
- `ss03`: upright **μόνο** `u → u.ss03` (όχι accented u)· italic script y:
  `y` και τα τονισμένα `ý ÿ ŷ ȳ ẏ ỳ ỵ ỷ ỹ → *.ss03`. Ασύμμετρο μεταξύ των δύο.
- `ss09`: Serbian Cyrillic: upright μόνο `б → б.ss09`· italic
  `б г д п т ш → *.ss09`.
- `ss10`: Bulgarian Cyrillic: 20 glyphs upright, 7 italic (`Ф в д ж з к ю` κ.λπ.
  με `.ss10`). Δίνει βουλγάρικα σχήματα ανεξάρτητα από τη γλώσσα· το `locl`
  τα δίνει μόνο όταν η γλώσσα είναι `bg`.
- `ss11`: Frankfurt-style κεφαλαίο ẞ (`U+1E9E → uni1E9E.ss11`) και στα δύο.
- `dlig`: discretionary ligatures: `st → s_t`, `tt → t_t` (upright), `ct`,
  `r_t`, `s_p`, `longs_t`, `f_fb/f_fh/f_fj/f_fk/f_f_l`, ολλανδικά
  `IJ`/`ij` με acute. Στο Italic το `t_t` είναι ήδη default μέσω `liga`· το
  `dlig` δίνει `st`, `ct`, `s_p` και τα ολλανδικά.
- `hlig`: historical ligatures `longs+t → longs_t`, `t+z → t_z.hlig`.

### Μη χρήσιμα / σπασμένα στο Google Fonts build (σχόλιο στα fonts.conf)

- `ss01`, `ss02`: τα υπόλοιπα των παγωμένων features. Στο upright αλλάζουν
  **μόνο** τα contextual `Q.long`/`Q.superlong` (`Q.long.ss01`/`.ss02`), όχι
  τα υπόλοιπα γράμματα· στο Italic δεν υπάρχουν καθόλου. Μην τα ενεργοποιείς
  σε κανονικό κείμενο.
- `smcp` / `c2sc`: δουλεύουν στο upright για τα περισσότερα Latin/Greek/
  Cyrillic, **αλλά** τα `a/g/l/y` έχουν παγωμένα glyphs (`a.ss01` κ.λπ.) που
  δεν καλύπτονται από το `smcp` και μένουν πεζά. Το Italic δεν έχει καθόλου
  `smcp` και το `c2sc` του αλλάζει μόνο 13 currency signs. Μην τα
  ενεργοποιείς ως γενικό κανόνα.
- `frac`, `numr`, `dnom`: οι κανόνες περιμένουν `zero…nine`, αλλά το cmap
  έχει `zero.lf…nine.lf`· τα ψηφία μένουν ίδια. Το `frac` αλλάζει μόνο το
  `slash → fraction`.
- `sups`, `subs`, `sinf`: ίδιο πρόβλημα στα ψηφία· αλλάζουν μόνο οι
  παρενθέσεις (`(`/`)` → `uni207D/uni207E`, `uni208D/uni208E`). Το `numr`
  και `dnom` δεν κάνουν τίποτα στα ψηφία.
- `ordn`: μόνο `No. → №` (`uni2116`)· `2a`/`2o` δεν αλλάζουν (το `a` είναι
  `a.ss01` και τα ψηφία `.lf`).
- `aalt`: υπάρχει (glyph-picker bucket, 716/173 mappings) αλλά το
  `fonttune alts` δεν βρίσκει κρυφά εναλλακτικά που να λείπουν από τα πάνω
  features· κανένας renderer δεν το εφαρμόζει σε κείμενο.
- Δεν υπάρχουν features `pnum`/`tnum`/`onum`, ούτε small caps στο Italic.
  Τα `.tf`/`.tosf` glyphs υπάρχουν στον πίνακα αλλά δεν υπάρχει feature να
  τα επιλέξει· ό,τι βλέπεις είναι lining proportional ψηφία (`.lf`).

## fontconfig / fonts.conf

Στο `~/.config/fontconfig/fonts.conf`:

- Η `Ysabeau Infant` μπήκε στη λίστα του `sans-serif`.
- Υπάρχει `<match target="font">` με `fontfeatures mode="assign_replace"`:
  ενεργά γράφονται τα HarfBuzz defaults (`kern liga ccmp locl calt mark mkmk`)
  ώστε να μη χρειάζεται bake· όλα τα προαιρετικά είναι σχολιασμένα. Για να
  ανοίξει κάποιο μόνιμα, βγάλε το σχόλιο και κάνε rebuild με
  `FONTTUNE_FEATURES=fonts.conf` (το `fonttune` ψήνει τα ενεργά στο `calt`
  και παραλείπει τα ALWAYS/REFUSED).
- Το `fontfeatures` το διαβάζουν μόνο Pango/GTK· Chromium, Electron, Firefox
  και Qt το αγνοούν. Για όλα τα προγράμματα, bake με `FONTTUNE_FEATURES=...`.

## Hinting / nohint

Το upstream δεν έχει bytecode. Στο default `variable` build το `fonttune` δεν
κάνει hint· στο `YI_VARIANT=static` κόβονται statics και το `hint` (ttfautohint
`balanced|sharp|natural|light`) είναι διαθέσιμο. Το bytecode τρέχει μόνο σε
`hintmedium/hintfull`· στο `hintslight` (GNOME) το FreeType χρησιμοποιεί τον
autohinter. Μέτρηση `fonttune xheight` στο default 12 pt / 16 ppem:
x-height +5.7% στο Regular (lowercase/capitals +1.2%), +3.9% στο Bold και στο
default του variable (−0.5%). Clean μεγέθη 9–14 pt: 12.5 pt (και τα δύο) και
9 pt (μόνο Regular). Για να μείνουν τα σχέδια όπως σχεδιάστηκαν
υπάρχει το `FONTTUNE_NOHINT=true` / `conf.avail/81-...-nohint.conf` που δίνει
`hintstyle=hintnone` μόνο για αυτές τις οικογένειες.

## Σύσταση για fonts.conf

Βλέπε το block στο `~/.config/fontconfig/fonts.conf`. Ενεργά μόνο τα defaults
(`kern liga ccmp locl calt mark mkmk`), τα υπόλοιπα προαιρετικά· το `zero`,
το `ss03`/`ss09`/`ss10`/`ss11`/`case`/`dlig`/`hlig` είναι τα μόνα που
δουλεύουν αξιόπιστα, ενώ `smcp`/`c2sc`/`frac`/`sups`/`subs`/`ordn` έχουν τα
γνωστά κενά λόγω του παγωμένου cmap.
