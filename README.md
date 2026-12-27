# macos-sequoia-fonts

Arch package recipe for macOS Sequoia **15.8.5 / 24H350**, Apple's public SF families and New York.

## Project layout

```text
PKGBUILD / .SRCINFO          Package metadata and installation
macos_sequoia_fonts.install  Post-install license reminder
build_fonts.py               Pure-Python OTA streaming extraction, filtering, dedup and Fontconfig generation
NOTICE.txt                   Package notice
```

## Sources

| Source | Files | Purpose |
| --- | --- | --- |
| Apple Developer CDN | `SF-Pro`, `SF-Compact`, `SF-Mono`, `SF-Arabic`, `SF-Armenian`, `SF-Georgian`, `SF-Hebrew`, `NY` DMGs | Public SF/New York fonts and installer licenses |
| [Apple Sequoia font page](https://support.apple.com/en-us/120414) | Current HTML, parsed during build | Installed/downloadable and document-support font lists |
| [Apple Font7 catalog](https://mesu.apple.com/assets/macos/com_apple_MobileAsset_Font7/com_apple_MobileAsset_Font7.xml) | Current XML plist | Asset URLs, sizes, SHA1 measurements and metadata |
| Apple Sequoia OTA CDN | 19 font-bearing PBZX/YAA1 payloads of the fixed 15.8.5 / 24H350 OTA ZIP | Fonts embedded in the system image (streamed via HTTP Range) |

## Installed layout

```text
/usr/share/fonts/macos-sequoia/
├── Platform/       # Official SF/New York downloads
├── Download/       # Selected Font7 fonts, deduplicated internally, flat
├── Library/        # Image /System/Library/Fonts
└── FontServices/   # Image FontServices ApplicationSupport
```

## Build

```sh
makepkg -s
# Optionally reuse a local OTA ZIP:
SEQUOIA_OTA_ZIP=/path/to/sequoia.zip makepkg -s
```

Only the recipe and helper script are published to AUR; font binaries and Apple licenses are fetched at build time and must not be redistributed.
