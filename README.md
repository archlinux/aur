# ttf-apple-hinted

Apple's SF Pro, SF Mono and New York fonts, tuned with
[fonttune](https://github.com/gaou-piou/fonttune) (optionally Nerd Fonts patched).
Build options are documented in the header of `PKGBUILD`.

> ttfautohint / CFF hinting (`HINTING`, `HINT_*`, `GASP_MODE`'s hinting path and the
> shipped `80-*.conf`) was removed: under hintslight FreeType ignores the bytecode.
> The measurements below stay as the record of why.

This file records **how these fonts actually get rendered on a GNOME/Wayland
desktop, and which settings you need so the hints in the package are used**.
It is based on source reading and measurements made on 2026-09-29.

Test system: HP OmniBook Ultra 14, GNOME 50.5 on Wayland, GTK 4.22.5,
cairo 1.18.6, pango 1.58.2, FreeType 2.14.3, fontconfig 2.18.3. Three displays,
all at scale 1.0: the built-in 2240×1400 14" panel (~190 dpi), an ASUS MB16AMT
15.6" 1080p (~141 dpi) and a Dell S2725HS 27" 1080p (~81 dpi).

---

## TL;DR — recommended settings

| Where | Setting | Why |
|---|---|---|
| gsettings `org.gnome.desktop.interface` | `font-rendering 'manual'` | Without it GTK4 forces `hintslight`, which ignores the package's hints |
| gsettings `org.gnome.desktop.interface` | `font-hinting 'medium'` | FreeType runs TrueType bytecode only at medium/full |
| gsettings `org.gnome.desktop.interface` | `font-antialiasing 'grayscale'` | GTK4 cannot do subpixel AA; keeps every toolkit consistent |
| `~/.config/gtk-4.0/settings.ini` | `gtk-hint-font-metrics=false` | Integer advances give uneven letter gaps; there is no gsettings key for this |
| fontconfig (global or the shipped snippet) | `hinting=true`, `hintstyle=hintmedium`, `autohint=false`, `rgba=none` | For fontconfig clients (Firefox, GTK3 fallbacks, etc.) |
| `/etc/fonts/conf.d/` | symlink `80-ttf-apple-hinted.conf` | Enables bytecode hinting for these families only, even if the global default is slight. Chromium/Electron are excluded (§10) |
| fontconfig, if hintmedium is global | `prgname` rule → `hintslight` for chrome, chromium, brave, helium, electron, code, … | At scale 1 Chromium rounds every glyph advance at hintmedium; no flag fixes it (§10) |
| environment | **no** `FREETYPE_PROPERTIES` stem-darkening tweak | It does not affect TrueType bytecode hinting at all |
| Firefox `user.js` / about:config | `gfx.text.subpixel-position.force-enabled = true` | At hintmedium Firefox rounds glyph advances and turns off subpixel positioning (§9) |
| build | default `HINT_PRESET=balanced`, not `natural` | `natural` glues i/j dots and diaereses at 10–12 px (§8) |
| build | default `STRIP_TRAK=true`, `TRAK_BAKE=13` | Removes Apple's `trak` table, which every program applies differently and Firefox applies 2–5× too strongly, and bakes its 13 pt tracking into the advances so spacing is the same everywhere (§11) |

Apply it:

```sh
gsettings set org.gnome.desktop.interface font-rendering manual
gsettings set org.gnome.desktop.interface font-hinting medium
gsettings set org.gnome.desktop.interface font-antialiasing grayscale
# gtk-4.0/settings.ini: gtk-hint-font-metrics=false
sudo ln -s /usr/share/fontconfig/conf.avail/80-ttf-apple-hinted.conf /etc/fonts/conf.d/
# Firefox profile user.js (restart Firefox): user_pref("gfx.text.subpixel-position.force-enabled", true);
```

On this machine `~/.scripts/import-gsettings.sh` does the gsettings part and
regenerates `~/.config/gtk-4.0/settings.ini` from `~/.config/gtk-3.0/settings.ini`
(it then locks the directory with `chattr +i`, so do not edit the gtk-4.0 file
by hand). Its source of truth is `gtk-xft-hintstyle` / `gtk-xft-rgba` in the
gtk-3.0 file.

Restart applications afterwards. Log out and back in for GNOME Shell to pick up the change.

---

## How the pieces fit together

```
app ──► pango ──► cairo font options ──┐
                                        ├─► cairo merges ──► FreeType load flags ──► glyph bitmap
fontconfig pattern (fonts.conf) ───────┘
```

Two layers can ask for a hint style: the **toolkit** (through cairo font
options on the pango context) and **fontconfig** (through the matched
pattern). What the font file contains only matters if the final FreeType load
mode actually executes its bytecode.

### 1. GTK4 `font-rendering=automatic` overrides everything

Since GTK 4.16 there is a `gtk-font-rendering` setting. In GTK 4.22.5,
`gtk_widget_update_pango_context()` (`gtk/gtkwidget.c`) does this in
**automatic** mode (the default):

```c
options = cairo_font_options_create ();
cairo_font_options_set_antialias   (options, CAIRO_ANTIALIAS_GRAY);
cairo_font_options_set_hint_metrics(options, CAIRO_HINT_METRICS_OFF);
cairo_font_options_set_hint_style  (options, CAIRO_HINT_STYLE_SLIGHT);
pango_context_set_round_glyph_positions (context, FALSE);
```

So in automatic mode **every GTK4/libadwaita app renders with hintslight**,
regardless of `font-hinting`, `gtk-xft-hintstyle` or fontconfig. Only in
**manual** mode does GTK build the options from `gtk-xft-antialias`,
`gtk-xft-hinting`, `gtk-xft-hintstyle` and `gtk-hint-font-metrics`.

### 2. cairo lets the toolkit override fontconfig

In `_cairo_ft_options_merge()` (`src/cairo-ft-font.c`), `options` are the
context's options and `other` the fontconfig pattern's:

```c
if (options->base.hint_style == CAIRO_HINT_STYLE_DEFAULT)
    options->base.hint_style = other->base.hint_style;
```

Fontconfig's `hintstyle` is used **only if the toolkit left it at DEFAULT**.
GTK4 in automatic mode sets SLIGHT explicitly, so `hintmedium` in `fonts.conf`
is silently ignored for GTK4. Then SLIGHT → `FT_LOAD_TARGET_LIGHT`, and
MEDIUM → `FT_LOAD_TARGET_NORMAL`.

### 3. `hintslight` does not use the package's hints

Measured with a small FreeType program: it renders a string with each load mode
and hashes the bitmaps. The font is `SF-Pro-Text-Regular.ttf` from this package,
the text is "Hamburgefonstiv Αλφάβητο 0123", and the result is the same at 13 and 15 px:

| Load mode | Result |
|---|---|
| `NO_HINTING` | unique |
| `TARGET_LIGHT` (hintslight) | **identical to `LIGHT + FORCE_AUTOHINT`** |
| `TARGET_LIGHT + NO_AUTOHINT` | identical to NORMAL |
| `TARGET_NORMAL` (hintmedium) | **identical to `NORMAL + NO_AUTOHINT`** → runs the ttfautohint bytecode |
| `TARGET_NORMAL + FORCE_AUTOHINT` | unique |

In other words, with hintslight FreeType uses **its own light autohinter** and
the TrueType instructions written by ttfautohint are never executed. They only
run at hintmedium/hintfull. That is the whole point of `font-rendering=manual`
plus `font-hinting=medium`.

hintmedium and hintfull render identically in cairo/pango. Chrome turns off
subpixel positioning at hintfull, so medium is preferred (see the PKGBUILD notes).

### 4. Where GTK4 reads each setting on Wayland

From `gdk/wayland/gdksettings-wayland.c` (GTK 4.22.5), confirmed at runtime:
`settings.ini` said `gtk-xft-hinting=0`, yet GTK reported 1.

| GtkSettings property | Source on GNOME/Wayland |
|---|---|
| `gtk-font-rendering` | gsettings `font-rendering` (wins over settings.ini) |
| `gtk-xft-antialias`, `gtk-xft-rgba` | gsettings `font-antialiasing`, `font-rgba-order` |
| `gtk-xft-hinting`, `gtk-xft-hintstyle` | gsettings `font-hinting` |
| `gtk-hint-font-metrics` | **only** `~/.config/gtk-4.0/settings.ini` (no gsettings key) |

Check what an app sees:

```sh
python3 -c "
import gi; gi.require_version('Gtk','4.0'); from gi.repository import Gtk
Gtk.init(); s=Gtk.Settings.get_default()
for p in ['gtk-font-rendering','gtk-xft-hinting','gtk-xft-hintstyle','gtk-xft-antialias','gtk-hint-font-metrics']:
    print(p, s.get_property(p))"
# expected: gtk-font-rendering 1 (MANUAL), 1, hintmedium, 1, False
```

### 5. Grayscale is correct

- GTK4 has no subpixel (ClearType-style) text: its compositing has no
  component alpha, so AA is always grayscale and `gtk-xft-rgba` does little.
- Turning on `rgba` would change only GTK3 and fontconfig clients such as
  Chrome, so different apps would render differently. It also gains little on
  the ~190 dpi panel.
- Keep `rgba=none` in fontconfig and `font-antialiasing 'grayscale'`.

### 6. Metric hinting (`gtk-hint-font-metrics`)

With `true`, pango rounds glyph advances to whole pixels. This also turns off
subpixel positioning. At 11 pt the letter gaps come out slightly uneven. With `false`,
glyphs are placed at fractional x positions. GTK still rounds the **y**
position to whole device pixels whenever hinting is on, so the vertical
(x-height, baseline) snapping from the bytecode is kept. The hints are
effectively vertical-only under FreeType's v40 interpreter anyway, so `false`
is the better combination.

### 7. Stem darkening does not apply here

The popular `FREETYPE_PROPERTIES="cff:no-stem-darkening=0 autofitter:no-stem-darkening=0"`
only affects the **CFF driver** and the **autohinter**. With the recommended
settings these fonts go through the TrueType bytecode interpreter, so the
variable has no effect on them. It only helps setups that use hintslight
(autohinter) or unhinted OTF/CFF fonts.

### 8. HINT_PRESET: keep `balanced` (q)

**Overall look.** Real GSK renders of SF Pro Text 11 pt (Regular and Bold),
taken with GTK4. "Ink" is the mean darkness, and edgeY/edgeX are the mean
pixel gradients (edge sharpness):

| Variant | ink | edgeY | edgeX |
|---|---|---|---|
| automatic (slight → autohinter) | 30.64 | 20.59 | 27.92 |
| manual medium + metric hinting | 29.62 | 19.75 | 26.94 |
| manual medium, no metric hinting, `n` (natural) | 30.63 | 20.76 | 27.89 |
| same, `q` (balanced) | 30.83 | 20.65 | 27.64 |

At UI sizes, `q` and `n` look almost the same. Metric hinting costs a little
weight and sharpness and makes spacing uneven, so it stays off.

**Dots and diaereses decide it.** The test counts glyphs whose dot or diaeresis
touches the letter body, meaning no pixel row below 25% coverage separates them.
It uses FreeType NORMAL (bytecode) on
`i j ï ä ö ü ϊ ë` × Regular/Medium/Semibold/Bold/Heavy, 40 cases per size.
Every variant was built the same way, with the PKGBUILD's flags:

| stem mode | 10px | 11px | 12px | 13px | 14px | 15px | 16px |
|---|---|---|---|---|---|---|---|
| `q` balanced (default) | 0 | 1 | 1 | 0 | 0 | 2 | 2 |
| `n` natural | **12** | **21** | **8** | 0 | 1 | 1 | 4 |
| `s` sharp | 2 | 8 | 1 | 0 | 0 | 0 | 0 |
| *(slight/autohinter, for reference)* | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

The failures are mostly Semibold/Bold/Heavy. `natural` visibly glues the dots
at 10–12 px (≈ 7.5–9 pt at 96 dpi: captions, small labels, panel text).
**Keep the default `balanced` preset.** `sharp` helps a little at 14–16 px but
is worse at 10–11 px.

For Inter the ranking is different: no stem mode glues a dot (0 of 392 at
10–16 px), so it defaults to `natural`, the least distorted. See
`ttf-inter-hinted/README.md`.

### 9. Firefox: uneven letter spacing at hintmedium

Firefox bypasses pango/GTK text rendering. It reads hinting from the
fontconfig pattern and renders through Skia/WebRender. In
`gfx/2d/ScaledFontFontconfig.cpp` (`UseSubpixelPosition`) and
`gfx/thebes/gfxFT2FontBase.cpp` (`ShouldRoundXOffset`, `GetFTGlyphExtents`),
subpixel positioning is allowed **only for hintstyle none or slight**. At
medium/full, Firefox:

- rounds every glyph position to a whole pixel, and
- takes the advance from `glyph->advance.x`, the hinted value rounded to an
  integer, instead of `linearHoriAdvance`.

The result is the uneven gaps GTK4 shows with metric hinting on. For example,
"Hamburgefonstiv Αλφάβητο 0123" in SF Pro Text at 13 px is 241.92 px unhinted
but 240.00 px hinted. The fix keeps the bytecode hinting and restores exact advances:

```js
// user.js in the profile (read once at startup, so restart Firefox)
user_pref("gfx.text.subpixel-position.force-enabled", true);
```

With the pref on, `ShouldRoundXOffset()` returns false. Firefox then uses
`linearHoriAdvance` and places glyphs at subpixel positions, while the glyph
outlines are still hinted by the font's bytecode (vertical snapping). This is the
same combination as GTK4 manual mode with `gtk-hint-font-metrics=false`.
Web content follows fontconfig's `sans-serif`, the browser UI the GTK font, so
both Inter and SF Pro Text are affected. Chrome has the same problem at
hintmedium but no pref to fix it; see §10.

Verified 2026-09-29 on Firefox Nightly: with the pref on, the uneven gaps are gone.

### 10. Chromium and Electron: keep them on hintslight

Earlier notes said Chrome "keeps subpixel positioning at hintmedium". That is
true for glyph *positions* but not for *advances*. Measured 2026-09-30 with
headless Chrome, SF Pro Text, 54 characters, JS `getBoundingClientRect()` per
glyph:

| fontconfig hintstyle | fractional advances | 16 px Bold line |
|---|---|---|
| hintnone / hintslight | 49/54 | 468.8 px |
| **hintmedium** | **0/54** | 475.0 px (+1.3 %, uneven gaps) |

Why, from source:

- `ui/gfx/font_render_params_linux.cc`: `subpixel_positioning = device_scale_factor > 1`.
  The renderer's `use_subpixel_positioning` comes from the same call
  (`renderer_preferences_util.cc`).
- `blink/.../web_font_render_style.cc`: `setSubpixel(true)` unless hintfull, but
  `setLinearMetrics(use_subpixel_positioning == 1)`, so linear metrics are off at scale 1.
- `SkFontHost_FreeType.cpp`: linear metrics are forced only for kNone/kSlight.
  At kNormal (hintmedium) the advance is the hinted, whole-pixel `advance.x`.

No command-line switch changes this. Only `--disable-font-subpixel-positioning`
exists, and `--force-device-scale-factor` > 1 also sets `hinting = NONE`.
The fix is a fontconfig `prgname` rule. prgname is the executable's basename
(`/opt/google/chrome/chrome` → `chrome`). The shipped snippet leaves those
programs out of its hintmedium edit:

```xml
<test qual="all" name="prgname" compare="not_eq"><string>chrome</string></test>
```

`qual="all"` makes the test pass when prgname is unset. If hintmedium is your
*global* default, also add a per-app `hintslight` rule after it:

```xml
<match target="font">
  <test name="prgname" compare="eq"><string>chrome</string></test>
  <edit name="hintstyle" mode="assign"><const>hintslight</const></edit>
</match>
```

Verified: with the rule, Chrome and Chromium report 49/54 fractional advances again.

### 11. `trak`: why Firefox letterspaces these fonts

SF Pro Text/Display/Rounded, SF Compact and New York ship an AAT `trak` table:
Apple's size-specific tracking. Three programs, three different answers, and
the disagreement is perfectly visible as letter-spacing. Measured with
SF Pro Rounded Regular, 20 capital `H` at 32 px, only the `trak` table differing
between the two files, through fontconfig:

| program | with `trak` | without | what it does |
|---|---|---|---|
| pango / GTK (13 px text) | 353 px | 319 px | applies it as written |
| Chromium / Skia | 455 px | 448 px | applies it as written (+22 units/glyph; the table asks 24) |
| **Firefox** | **484 px** | 448 px | **applies it ~5× too strongly** (+115 units/glyph) |

448 px is what `hmtx` says (20 × 1432/2048 × 32), so "without" is the design
width. A 57-character sentence at 13 px tells the same story in body text:

| 13 px sentence | width |
|---|---|
| GTK | 353 px |
| Chromium | 348 px |
| Firefox, `trak` in the font | **377 px** |
| Firefox, `trak` removed | 315 px |

So `trak` does not just move text by a pixel: at 13 px it adds 0.5 px per glyph
as designed (that is Apple's intent, and it is why Rounded looks airy), and
Firefox adds 1.1 px. That is the "large gaps between letters" — nothing is
broken in the font, the browser just reads a table nobody else reads the same
way.

The table is *per family*, and the sign is not always positive: SF Pro Text
reads +12 units at 11pt, 0 at 12pt and −47 at 17pt, so it gets tighter at large
sizes, while SF Pro Rounded is positive from 6 pt up to 80 pt and therefore
always looser (174 units at 6pt, 92 at 12pt, 52 at 16pt, 24 at 32pt, 0 at 80pt).

**What this package does:** `STRIP_TRAK=true` (the default since pkgrel 7)
removes the table from every selected font before any other step, so the
conversion, patching, hinting and feature baking all work on fonts that have no
tracking at all. Verified on the built package in both engines, 13 px and 32 px:

| after stripping | 32 px, 20×`H` | 13 px sentence |
|---|---|---|
| Firefox | 448 px | 315 px |
| Chromium | 448 px | 314 px |
| GTK | – | 319 px |

All three agree within 1 %, and Firefox no longer differs from the rest of the
desktop. The cost is that GTK also stops applying Apple's tracking, so text is
about 10 % tighter at 13 px than it used to be (and slightly wider at 17 pt and
above in SF Pro Text, whose tracking is negative there).

**Baking the tracking back in (`TRAK_BAKE`, default 13, since pkgrel 8).**
Stripping alone leaves GTK and Chromium without the tracking they used to
apply, so body text was ~10 % tighter everywhere, not just in Firefox.
`strip_trak.py --bake 13` reads the normal track (0.0) of the table at 13 pt,
interpolating between the table's sizes, and adds it to every advance in `hmtx`
before deleting the table. SF Pro Rounded Regular gets +80 units/glyph (a
61-character sentence at 13 px goes from 335 px to 366 px), SF Pro Text −12
(382 → 378 px; Apple tightens Text at 13 pt). Every program reads `hmtx` the
same way, so Firefox, Chromium and GTK agree again, now at Apple's body-text
spacing. The cost: the value is one constant for all sizes, where the table
shrinks with size (Rounded: 80 at 13 pt, 24 at 32 pt), so headings are looser
than Apple sets them. `TRAK_BAKE=0` gives the plain design widths; variable
fonts are left untouched. Pick the size body text is read at.

`STRIP_TRAK=false` keeps Apple's behaviour, and then `TRACKING=true` (also
available as its own build option) is what makes it reachable: HarfBuzz applies
`trak` only when the font also has STAT (`hb-ot-shape.cc`:
`apply_trak = has_tracking && STAT->has_data()`), and Apple's static fonts ship
without one. `add_stat.py` adds a minimal one — a `wght` and an `ital` axis
describing what the font already is — which changes no family, style or weight
in fontconfig. The two options do opposite things, so `STRIP_TRAK=true` forces
`TRACKING` off.

`trak` and STAT survive `otf2ttf` and `ttfautohint`; font-patcher (FontForge)
drops both. With `NERD_PATCH=true` and `trak` left or set to `stat`, the build
copies each source font's `trak` back onto its patched font
(`font_meta.py restore-trak`) and, for `stat`, adds STAT again.

font-patcher also rewrites the OpenType layout: most of SF Pro's kerning is lost
(FontForge: "kern ... is too big. Will not be useable"), the `cvNN` labels go,
a `GDEF` that classes no mark is added, and SF Mono's zero-width accents get a
cell of their own. Every patched font therefore gets the glyphs of its source
back at their own IDs and the source's `GSUB`, `GPOS`, `GDEF` and `kern`
(`font_meta.py restore-layout`), before the other steps run.

### 12. Other variants measured and rejected (2026-09-30)

FreeType simulation, 4 weights (Regular…Bold) × 8 sizes (12–20 px), glyphs
placed at quarter-pixel x like GSK. "glued" = dot/diaeresis with no row under
25 % coverage between it and the body (`i j ï ä ö ü ϊ ϋ ë ΐ ΰ`). "height" =
flat and round letters disagree on x-height (Latin, Greek), cap height or
baseline.

| mode | glued | height mismatches | ink vs outline |
|---|---|---|---|
| none | 65 | 27 | 1.000 |
| slight (autohinter) | 47 | 0 | 1.015 |
| **medium (package bytecode)** | **2** | **0** | 1.003 |
| full + `autohint=true` | 33 | 0 | 1.025 |
| slight + `autofitter:no-stem-darkening=0` | 72 | 0 | 1.075 |

- **slight fails at 9 pt Bold.** All 11 diacritics merge into the letter.
  The real GTK4 render shows the same. medium keeps a clean gap.
  At 11 pt the two are almost identical.
- **`manual` + slight is pixel-identical to `automatic`.** Diff 0.000 on a real
  GSK render, so `font-rendering manual` does nothing unless `font-hinting` is
  medium/full.
- **Stem darkening** only runs in the autohinter's light mode. It darkens by
  about 7 % and glues more dots ("illicit" → "IIIIcIt" at Bold 9 pt).
- **`GDK_DEBUG=linear`** (linear blending, which FreeType asks for with stem
  darkening) makes dark-on-light text much lighter: GSK ink 13.1 with darkening,
  11.8 without, vs 17.9 by default. Rejected either way.

## Features in apps that ignore fontconfig (`FEATURE_DEFAULTS`)

Everything above is about hinting. This section is about the other half of what
makes text look right: OpenType features, and the fact that most programs never
see the ones `~/.config/fontconfig/fonts.conf` asks for.

fontconfig's `fontfeatures` property is read by pango/GTK only. Chromium,
Electron, Qt, LibreOffice and kitty shape text without it, and in a browser only
the page CSS can ask for a feature. A font cannot declare a feature "on by
default" either: a shaper applies a fixed list (`ccmp locl mark mkmk kern calt
liga clig rlig`) and ignores what the LangSys happens to register. So the only
way to make a feature the default *everywhere* is to move its lookups into one
of those features. `make_features.py` does that into `calt`, and
`FEATURE_DEFAULTS` runs it as the last build step:

```sh
FEATURE_DEFAULTS="ss06,cv07,case" makepkg -si
```

`makepkg` asks for this during the build (Enter = bake nothing), together
with whether to install a renamed copy so the stock look stays available;
the variables below are what an unattended build uses.

That is exactly the set the SF Pro Text block in `~/.config/fontconfig/fonts.conf`
turns on for pango, so GTK, Chromium, Electron, Qt and LibreOffice then agree.
(`ss02`, also active there, is already part of `ss06`.) Add `ss03` — the centred
colon — and the build gives it to every family that can draw it and quietly
leaves SF Mono out, because that family cannot: see `_FEATURE_SKIP` below.

Instead of typing the list you can take it from that file:

```sh
FEATURE_DEFAULTS=fonts.conf makepkg -si
```

The build reads the tags that are **active** (uncommented) in the `fontfeatures`
of every `<match target="font">` for the selected Apple families (SF Pro, SF
Compact, SF Mono, SF Arabic, New York and their Nerd Font names) in
`~/.config/fontconfig/fonts.conf` (another file: `APPLE_FONTS_CONF`) and bakes
the union. Skipped with a note: negated tags (`-calt`), the tags every shaper
already applies (`kern liga ccmp locl calt mark mkmk`), the ones
`make_features.py` refuses (`aalt ordn dlig salt hlig hist`) and, at bake time,
the tags none of the built fonts has. `_FEATURE_SKIP` still applies, so `ss03`
stays out of SF Mono.

### What the fonts actually have

The `cvXX` names below are the fonts' own UI labels, read out of the name table
through the `cvXX` FeatureParams — Apple documents them inside the font:

| tag | SF Pro Text / Display | SF Pro Rounded |
|---|---|---|
| `cv01` | straight-sided six and nine | straight-sided **six** only |
| `cv02` | open four | straight-sided **nine** |
| `cv03` | seriffed capital J | **open four** |
| `cv04` | vertically centred colon | vertically centred colon |
| `cv05` | seriffed capital I | seriffed capital I |
| `cv06` | tailed lowercase l | tailed lowercase l |
| `cv07` | one-storey a | one-storey a |
| `cv08` | slashed zero | slashed zero |
| `cv09` | small dollar sign | dollar sign, third form |
| `cv12` | serifed digit one | serifed digit one |
| `cv13` | wide square root | — |

`ss01`–`ss07` are Apple's duplicates of the same substitutions, for apps that
cannot ask for `cvXX`: `ss01`=cv01, `ss02`=cv02, `ss03`=cv04, `ss04`=open
currency signs, `ss06`=the union of 0 4 6 9 I J l, `ss07`=cv07. `ss09` and
`ss12`–`ss17` are private-use SF Symbols variants and do nothing to text.

Three things worth knowing before choosing a set:

- **The same tag means different things in different families.** `ss03` is the
  centred colon in SF Pro, but *removes the slash from the zero* in SF Mono —
  whose default zero is the slashed one (3 contours against 2: Apple ships the
  slashed zero as the default there), and the family has no `colon.uc` glyph at
  all. For a slashed zero in SF Pro use `cv08`.
- **The `cvXX` numbers shift between optical sizes**, as the table shows: one
  global list cannot mean "open four" everywhere. That is Apple's numbering.
- **The families do not carry the same features at all.** SF Mono has only
  `c2sc ccmp locl smcp ss03 ss04` (no `liga`, no `calt`, and no code ligatures
  in this release); New York Small has `c2sc calt ccmp locl onum smcp ss01 tnum`
  — and its centred colon is `ss01`, not `ss03`.

### A tag one family cannot honour does not cost you the build

The rule is: **every font gets what it can support out of the list you asked
for**. Nothing aborts, and nothing is dropped for everybody.

- A tag the family does not have is skipped for that family, with a note.
- A tag the family *has* but which means something else there is listed in
  `_FEATURE_SKIP` in the PKGBUILD and skipped for that family only. Today that
  is one rule:

  ```sh
  _FEATURE_SKIP=(
    'ss03=SF ?Mono|SF Mono has no colon.uc glyph; its ss03 would replace the slashed zero with a plain one'
  )
  ```

  The regex is matched against the family name, the `nameID 16` name and the
  file name, so `SF ?Mono` also matches a Nerd Fonts-patched `SFMono Nerd Font
  Mono` and survives FontForge's garbage in `nameID 16`.
- A tag **no** font in the set has is still an error — that is a typo, not a
  family limitation.

`make_features.py` prints what it did, per file and then as a summary:

```
  SF-Pro-Text-Regular.otf: 'SF Pro Text' calt += ss06,cv07,case,ss03
== summary
  SF Mono                        12 file(s)  nothing it could use
  SF Pro Text                    18 file(s)  ss06,cv07,case,ss03
  'case' missing from 12 file(s), skipped there
  'cv07' missing from 12 file(s), skipped there
  'ss06' missing from 12 file(s), skipped there
  'ss03' left out of 12 file(s) that have it: SF Mono has no colon.uc glyph;
         its ss03 would replace the slashed zero with a plain one
```

Measured on the built package with `ss06,cv07,case,ss03` and SF Mono included:
SF Pro Text gets `12:34` → `one two colon.uc three four` and `calt 0` puts the
baseline colon back, while SF Mono's zero keeps its slash (35 points, 3
contours) and its colon stays on the baseline — i.e. exactly what it ships. The
same holds for a Nerd Fonts-patched build: `SFMono Nerd Font Mono` matches the
rule through the file name, and all 12 files are left alone.

One family is *not* covered by the rule and cannot be: New York Small's centred
colon is `ss01`, not `ss03`, so choosing `ss03` leaves New York as it is. Ask for
`ss03,ss01` if you build New York on its own and want the colon moved there too
(`ss01` in SF Pro is the alternate six and nine, so do not combine the two on a
set that has both).

Never bake `aalt` (every alternate at once), `ordn` (`H2O` → `H2º`), `smcp`/`c2sc`
(they would replace every lowercase letter) or `rtlm` (it mirrors the square root
for RTL); `make_features.py` refuses the first three. `tnum`/`frac`/`numr`/`dnom`/
`sups`/`subs` are per-context requests, not defaults.

### The fonts' own `calt` is not empty

`~/.config/fontconfig/fonts.conf` used to call SF Pro's `calt` "an empty shell: 4
lookups, 0 substitutions". That is wrong, and the error only shows up in a
*contextual* test: `calt` centres the colon **between two digits**, and in SF Pro
it also swaps the florin when it sits next to a digit or a slash:

```
12:34   calt on: one two colon.uc three four   calt off: one two colon three four
1:a     no change (needs digits on both sides)
ƒ0      calt on: florinsign zero               calt off: fhook zero
```

SF Pro Text, SF Pro Display, SF Pro Rounded and New York Small all do the colon;
SF Mono has no `calt` at all, so a colon there stays on the baseline at all
times. Baking features *adds* lookups to that `calt`, so the colon rule keeps
working — but `font-feature-settings: "calt" 0` turns it off together with the
baked features. Measured in Chromium at 48 px on `0O 4 a (Α) [Β] 12:34 Iily Jj`:
baked with no CSS is **0 differing pixels** from stock plus
`font-feature-settings: "ss06" 1, "cv07" 1, "case" 1`, 5696 pixels differ from
the stock font, and with `"calt" 0` on both fonts the difference is again **0** —
the 146 pixels left over against stock are the colon, not a leak.

### `FEATURE_FAMILY` is a suffix here

The single-family packages take a full new name; this one builds up to thirteen
families at once, so `FEATURE_FAMILY=" Alt"` appends to each family name
(`SF Pro Text Alt`, `SF Mono Alt`) and to the PostScript names
(`SFProTextAlt-Regular`). Families that carry none of the requested tags are
renamed too, so nothing collides with the stock install. The value must not end
in a pango style word (`Bold`, `Thin`, `Italic`, …). The shipped
`80-ttf-apple-hinted.conf` reads the family names out of the packaged
fonts, so it covers the renamed families; a fontconfig rule or page CSS that
names `SF Pro Text` no longer matches.

### Nerd Fonts patched builds

font-patcher keeps every GSUB feature (verified on a patched SF Pro Text and SF
Mono: `cv01`–`cv13`, `ss01`–`ss17`, `case`, and their substitutions survive), so
baking works on the patched path too. FontForge does damage the *name* table,
though, and both symptoms break something:

- `nameID 16`/`17` get FontForge's own strings (`sage.fill\n`). fontconfig
  prefers 16 over 1, so a patched SF Pro advertised
  `最攀਀ऀ攀砀挀氀愀洀愀琀椀漀渀洀愀爀欀⸀洀` as its family — and the
  `80-ttf-apple-hinted.conf` generated for such a build listed that name,
  so the bytecode-hinting rule never matched a real font.
- FontForge adds a duplicate Mac-Roman copy of Apple's 60 KB licence string,
  which pushes the name table past the format's 64 KB limit (92 KB of strings).
  Past that no tool can write the font back out — fontTools fails with
  `ValueError: Value 91040 does not fit in format H for offset` — so baking
  would not be possible at all.

`fix_names.py` repairs both: it copies nameID 1/2 into 16/17 and drops the
duplicate Mac licence records, but only when the table really does not compile,
so fonts that are fine are left byte-for-byte alone.

## Optical spacing (`EVEN_SPACING`)

    EVEN_SPACING=all makepkg -si          # or greek / latin / latin,greek,cyrillic

Adds a GPOS kern lookup (`even_spacing.py`, same script as in `ttf-akt-hinted`) that
evens out the optical gap between letter pairs. For every lowercase and every
uppercase pair it measures the area between the outlines up to x-height / cap
height (profiles clamped at a depth, so open shapes such as c, e, ς are not
over-credited) and moves the pair towards the median gap of its script. Pairs
Apple already kerned are left alone; accented letters follow their base letter.

It runs on every selected file after OTF→TTF conversion / Nerd patching and
before hinting, so it works with `HINTING` on or off and with every renderer
(only GPOS changes). SF Mono is monospaced and is skipped; so is any font without
a `kern` feature.

Calibrated per file against the pairs Apple kerned by hand (depth and strength
with the best correlation, falling back to 0.22 / 0.8 when r < 0.25). Measured
2026-11-05: SF Pro Text Regular 5195 pairs, depth 0.28, strength 0.40, r 0.38, gap
spread (std, units/1000) 53.8 → 44.5; New York Small 1166 pairs, depth 0.35,
strength 0.60, r 0.49, 47.9 → 38.7. Weaker than on Akt (r 0.41–0.60) because
Apple's own kerning is dense, so most pairs are left to it. Size limits follow
`EVEN_PPEM` (default 16: max kern 1 px, min 0.1 px); `EVEN_STRENGTH`,
`EVEN_DEPTH`, `EVEN_MAX`, `EVEN_MIN` override the calibration.

**Not carried over: `REGULAR_WGHT=auto`.** `fit_weight.py` finds the Regular whose
horizontal bars land on whole pixels at 16 ppem. SF Pro's static Regular equals
the variable font at wght 400 (bars 1.27 px, stems 1.36 px) and the best fit is
wght 390, 2 % less ink and no visible difference; applying it would mean
replacing the static Display/Text/Rounded by cuts of a variable font that has
no Rounded. **`HINTING` under `hintslight`:** FreeType's autohinter ignores the
bytecode, so ttfautohint only pays off with `hintmedium`/`hintfull`.

**`PIXEL_GRID=16` (default off).** Rounds every advance and kern value to a whole
pixel at 16 ppem (`pixel_grid.py`, static TrueType only, runs after
`EVEN_SPACING`). With subpixel positioning each letter starts on a different
fraction of a pixel, so one stem is drawn as a dark column here and two grey ones
there and a word looks unevenly bold. Measured in headless Firefox 159 (SF Pro
Rounded Regular, 16 px, grayscale): six different stem profiles for identical
letters become one. The price is spacing: gap spread 0.54 -> 0.78 px, the same as
turning subpixel positioning off. Only at the chosen size; others behave as before.

**`OTF2TTF` (default `true`).** With `HINTING=false` the static OTFs are still
converted to TrueType outlines (cu2qu, no ttfautohint). At `hintslight`
FreeType runs its autohinter on TrueType outlines (it snaps the x-height and
horizontal stems) but the native CFF engine on OTF, and Apple's OTFs carry no
CFF hints, so nothing gets snapped. `OTF2TTF=false` keeps the OTFs;
`HINTING=true HINT_ENGINE=cff` also keeps them.

## Verifying on your own system

1. **Effective GTK4 settings:** see the Python snippet in §4.
2. **Which file fontconfig matches, with which options:**
   ```sh
   fc-match -v "SF Pro Text:pixelsize=14.6667" file hinting hintstyle autohint antialias rgba
   ```
   Expect the `/usr/share/fonts/apple/...ttf` file, `hintstyle: 2` (medium) and `autohint: False`.
3. **Does a load mode run the bytecode?** Compare bitmap hashes per load mode,
   as in §3. The core of the test program (build it with
   `gcc -include stdlib.h ftcmp.c $(pkg-config --cflags --libs freetype2)`):
   ```c
   FT_Set_Pixel_Sizes(face, 0, ppem);
   for each char: FT_Load_Glyph(face, FT_Get_Char_Index(face, c), flags);
                  FT_Render_Glyph(face->glyph, FT_RENDER_MODE_NORMAL);
                  hash bitmap_left, bitmap_top and every bitmap byte
   ```
   If `TARGET_LIGHT` hashes the same as `TARGET_LIGHT | FORCE_AUTOHINT`, the
   autohinter is in use. If `TARGET_NORMAL` hashes the same as
   `TARGET_NORMAL | NO_AUTOHINT`, the font's bytecode is in use.
4. **Real GTK4 rendering:** render a `Gtk.Label` offscreen with
   `Gtk.WidgetPaintable` → `Gtk.Snapshot` → `win.get_renderer().render_texture()`.
   To compare automatic and manual mode in one process, set
   `gtk-font-rendering` and `gtk-hint-font-metrics` on `Gtk.Settings.get_default()`.

### Pitfalls met during testing

- **Test fonts must have a unique family name.** A `ttfautohint --dehint` copy
  keeps the family name "SF Pro Text". When its directory is added through a
  custom `FONTCONFIG_FILE`, it can shadow the installed font, so you end up
  comparing *unhinted* output without noticing. Always check with `fc-match ... file`,
  and give rebuilt test fonts a suffix (`ttfautohint -F " test"`).
- `ttfautohint -w` is the deprecated `--strong-stem-width` option, not the stem
  mode. Use `-a` / `--stem-width-mode`. The PKGBUILD already does.
- Offscreen cairo tests without GTK are misleading for metrics-off modes. The
  baseline lands on fractional pixels and blurs horizontal edges, while GSK
  rounds it.
- **fontconfig 2.18 still loads `$XDG_CONFIG_HOME/fontconfig/` when
  `FONTCONFIG_FILE` is set.** An "isolated" test config is silently overridden by
  your own `fonts.conf`. Set `XDG_CONFIG_HOME` to an empty directory as well.
  `FC_DEBUG=4` also prints "Add Rule" lines for files that are only *scanned*
  (e.g. every `conf.avail` entry), so the trace alone does not show which rules are active.
- Comparing RGBA screenshots with `ImageChops.difference(...).getbbox()` only
  looks at the alpha channel. Composite onto white and compare the grey values.

---

## Sources

- GTK source 4.22.5: `gtk/gtkwidget.c`, `gtk/gtksettings.c`, `gdk/wayland/gdksettings-wayland.c`
- cairo source 1.18.4: `src/cairo-ft-font.c` (`_cairo_ft_options_merge`)
- [GTK blog – On fractional scales, fonts and hinting](https://blog.gtk.org/2024/03/07/on-fractional-scales-fonts-and-hinting/)
- [Gtk.Settings:gtk-font-rendering](https://docs.gtk.org/gtk4/property.Settings.gtk-font-rendering.html)
- [FreeType – On slight hinting, proper text rendering, stem darkening and LCD filters](https://freetype.org/freetype2/docs/hinting/text-rendering-general.html)
- [FreeType driver properties](http://freetype.org/freetype2/docs/reference/ft2-properties.html)
- [ArchWiki – Font configuration](https://wiki.archlinux.org/title/Font_configuration)
