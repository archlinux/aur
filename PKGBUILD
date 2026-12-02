# Maintainer: Arthur Simão <arthursimao312@gmail.com>
pkgname=gambiarra-infinite-bin
pkgver=5.0.0
pkgrel=1
pkgdesc="GambiarraInfinite V5 - AI coding desktop app (Linux port of LarpCode/OpenCode)"
arch=('x86_64')
url="https://github.com/ArthurSimin/GambiarraInfinite"
license=('MIT')
depends=('electron44' 'ripgrep')
provides=('gambiarra-infinite')
conflicts=('gambiarra-infinite')
install=gambiarra-infinite.install
# opencode-cli is a Bun standalone executable: stripping discards the embedded
# bundle and leaves a bare runtime that no longer knows the `serve` command.
options=('!strip' '!debug')

# The GambiarraInfinite CLI is a Bun standalone executable (a fork of the
# OpenCode v2 CLI with the Gambiarra additions baked in): the whole /_larpcode/*
# API — GambiarraAPI Marketplace, jailbreaks, images, free-route, Tor — plus the
# `serve` web UI the desktop shell opens.
#
# It is *not* the stock upstream CLI: that one has no /_larpcode routes, so the
# Marketplace POST hits the SPA fallback and returns HTTP 405.
#
# V5 replaced the Electron desktop with Tauri. The Linux port keeps a thin
# Electron shell (main.js/preload.js/bridge.js) around the web UI served by the
# CLI; these files are shipped from the AUR repo so shell fixes do not require a
# new binary payload.
_cliver=5.0.0
_cliasset=gambiarra-infinite-cli-linux-x64.zst

source=(
  "LICENSE"
  "${_cliasset}::${url}/releases/download/v${pkgver}/${_cliasset}"
  "main.js"
  "preload.js"
  "bridge.js"
  "package.json"
  "icon.png"
  "icon-32.png"
  "icon-64.png"
  "icon-128.png"
  "icon-256.png"
  "icon-512.png"
  "warp-install.sh"
  "ai.larpcode.desktop.dev.metainfo.xml"
)
# The CLI asset is a raw single-file zstd stream, not a tarball: skip makepkg's
# auto-extraction and unpack it by hand in package().
noextract=("${_cliasset}")
makedepends=('zstd')
# LICENSE
sha256sums=('625f0f619133f89bbbb2abe37369613dfa1885eba1e50d02170deb62bb42cb6b'
            'eef46239caea88135c9d4738714c7d37cf32292b5515f97b287fe22dd0321e39'
            'ca3a1b65e950d24ed13ca8bf3cb647ab683a9ad794735752d58622f46cc3b778'
            'a0b3560f094edc67523a73d797fccfb608fbdb0fa3761f0dd813e836a001f68c'
            '08d6709f87fd2c96088d3e85bfe7ac49eab0a707bd899781853d89ee708d4f48'
            'abe079583315353341a59f090eca1e33b6328bedec9255657299344b89b45e23'
            'ce35477327b84f564523d83ea25a39a03a9feb7c1ff4b52da4d6b7b077c37fc5'
            'a73cade7b3f5b327687add6f4cc6b3190695ce548ef60c9396e2246fdf56cd4a'
            '8af807b2f4be0d7321dad0829c8bf10e883b2b1b6ef9adb153495d999b8d160b'
            'f2cbf165e327155f5c1e342f453cb01989604a40590315bfbc05dffaaa38b39e'
            'aec7e9054c82dc600dac0ecbc2d3b181c38860c59076b0eb35ccf5ee3c8a1349'
            '9d929b3f1432710613f05c579217d94c507f11923f8d2cc1e46dbd0f3b9ac7b8'
            'e148e36d4c71598747c32bcb9b54fc7ae9e478fce1d6efba03ec9513bdaf42da'
            '2c4086605fcf2e74b195f4e62acbb2050acb4c0f18e074d4a07deb976cd30405')

package() {
  local _appdir="${pkgdir}/usr/lib/gambiarra-infinite"
  install -d "${_appdir}"

  # --- GambiarraInfinite CLI (Bun standalone, raw zstd stream) -------------
  # makepkg links sources into $srcdir and zstd refuses to read symlinks, so
  # resolve the real path first.
  zstd -dc -- "$(readlink -f "${srcdir}/${_cliasset}")" > "${_appdir}/opencode-cli"
  chmod 755 "${_appdir}/opencode-cli"
  printf '%s' "${_cliver}" > "${_appdir}/opencode-cli.version"

  # --- Linux desktop shell (Electron) -------------------------------------
  install -Dm644 "${srcdir}/main.js"      "${_appdir}/main.js"
  install -Dm644 "${srcdir}/preload.js"   "${_appdir}/preload.js"
  install -Dm644 "${srcdir}/bridge.js"    "${_appdir}/bridge.js"
  install -Dm644 "${srcdir}/package.json" "${_appdir}/package.json"
  install -Dm644 "${srcdir}/icon.png"     "${_appdir}/icon.png"

  # --- native Cloudflare WARP installer -----------------------------------
  # The CLI runs it relative to its own executable.
  install -Dm755 "${srcdir}/warp-install.sh" "${_appdir}/warp-install.sh"

  # --- AppStream metadata --------------------------------------------------
  install -Dm644 "${srcdir}/ai.larpcode.desktop.dev.metainfo.xml" \
    "${pkgdir}/usr/share/metainfo/ai.larpcode.desktop.dev.metainfo.xml"

  # --- launcher ------------------------------------------------------------
  install -Dm755 /dev/stdin "${pkgdir}/usr/bin/gambiarra-infinite" <<'EOF'
#!/bin/bash
APPDIR="${GAMBIARRA_APPDIR:-/usr/lib/gambiarra-infinite}"
XDG_CONFIG_HOME="${XDG_CONFIG_HOME:-$HOME/.config}"
flags=()
if [[ -f "$XDG_CONFIG_HOME/gambiarra-infinite-flags.conf" ]]; then
  mapfile -t flags < <(grep -vE '^[[:space:]]*(#|$)' "$XDG_CONFIG_HOME/gambiarra-infinite-flags.conf")
fi
exec electron44 --class=gambiarra-infinite "${flags[@]}" "$APPDIR" "$@"
EOF

  # --- desktop entry -------------------------------------------------------
  install -Dm644 /dev/stdin "${pkgdir}/usr/share/applications/gambiarra-infinite.desktop" <<'EOF'
[Desktop Entry]
Type=Application
Name=GambiarraInfinite V5
GenericName=AI Coding App
Comment=Write and run code with the AI model and provider you choose
Exec=gambiarra-infinite %U
Icon=gambiarra-infinite
Terminal=false
Categories=Development;IDE;TextEditor;
Keywords=ai;code;editor;opencode;gambiarra;
StartupNotify=true
StartupWMClass=gambiarra-infinite
EOF

  # --- icons ---------------------------------------------------------------
  install -Dm644 "${srcdir}/icon-32.png"  "${pkgdir}/usr/share/icons/hicolor/32x32/apps/gambiarra-infinite.png"
  install -Dm644 "${srcdir}/icon-64.png"  "${pkgdir}/usr/share/icons/hicolor/64x64/apps/gambiarra-infinite.png"
  install -Dm644 "${srcdir}/icon-128.png" "${pkgdir}/usr/share/icons/hicolor/128x128/apps/gambiarra-infinite.png"
  install -Dm644 "${srcdir}/icon-256.png" "${pkgdir}/usr/share/icons/hicolor/256x256/apps/gambiarra-infinite.png"
  install -Dm644 "${srcdir}/icon-512.png" "${pkgdir}/usr/share/icons/hicolor/512x512/apps/gambiarra-infinite.png"

  install -Dm644 "${srcdir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}