# Maintainer: Arthur Simão <arthursimao312@gmail.com>
pkgname=gambiarra-infinite-bin
pkgver=5.0.2
pkgrel=1
pkgdesc="GambiarraInfinite V5 - AI coding desktop app (Linux port of LarpCode/OpenCode)"
arch=('x86_64')
url="https://github.com/ArthurSimin/GambiarraInfinite"
license=('MIT')
depends=('electron44' 'ripgrep' 'tor' 'curl-impersonate' 'whisper-cpp' 'zstd')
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
# V5 replaced the Electron desktop with Tauri. The Linux port keeps a thin
# Electron shell (main.js/preload.js/bridge.js) around the web UI served by the
# CLI. Tor/curl-impersonate/whisper come from the system packages and are
# exposed to the CLI through deps/ symlinks.
_cliver=5.0.0
_cliasset=gambiarra-infinite-cli-linux-x64.zst
_model=ggml-tiny.bin

source=(
  "LICENSE"
  "${_cliasset}::${url}/releases/download/v${pkgver}/${_cliasset}"
  "${_model}::https://huggingface.co/ggerganov/whisper.cpp/resolve/main/${_model}"
  "main.js"
  "preload.js"
  "bridge.js"
  "package.json"
  "update-user.sh"
  "update-system.sh"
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
sha256sums=('625f0f619133f89bbbb2abe37369613dfa1885eba1e50d02170deb62bb42cb6b'
            '4f4c01fd906fadfb093399a32cb1dad830a84b731876dab77937305874a6a217'
            'be07e048e1e599ad46341c8d2a135645097a538221678b7acdd1b1919c6e1b21'
            '84fc7a4be4ebe4d336235de47550c421c86b6bbf61f8f585be6c24b573731f6d'
            '311832c0227a943982e42f09087ef50597506c0fdc8f57f94c254712bac6cc44'
            '2d33eb19a29250f9ba0f8c8effdcc40c25001996dd8f4f4a9697e1369a34994a'
            'e40edeb07276d5fcb2baf357955decc1b1c42f62f4d3b03bde0cfe337d2e6123'
            'aec2b990008860fef44c2e7408a32206908a4ef22656367c0f9bd6d417a500a2'
            '6167d38f4732eaffe6ee5d99cf23e3bfcbccc94ee91965708a6892f7ce61161b'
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
  zstd -dc -- "$(readlink -f "${srcdir}/${_cliasset}")" > "${_appdir}/opencode-cli"
  chmod 755 "${_appdir}/opencode-cli"
  printf '%s' "${_cliver}" > "${_appdir}/opencode-cli.version"

  # --- Linux desktop shell (Electron) -------------------------------------
  install -Dm644 "${srcdir}/main.js"         "${_appdir}/main.js"
  install -Dm644 "${srcdir}/preload.js"      "${_appdir}/preload.js"
  install -Dm644 "${srcdir}/bridge.js"       "${_appdir}/bridge.js"
  install -Dm644 "${srcdir}/package.json"    "${_appdir}/package.json"
  install -Dm644 "${srcdir}/icon.png"        "${_appdir}/icon.png"
  install -Dm755 "${srcdir}/update-user.sh"  "${_appdir}/update-user.sh"
  install -Dm755 "${srcdir}/update-system.sh" "${_appdir}/update-system.sh"

  # --- dependencies exposed to the CLI ------------------------------------
  # The CLI looks for deps/<name>/<binary> next to its executable. Use the
  # distro packages instead of shipping duplicate binaries.
  install -d "${_appdir}/deps/tor" "${_appdir}/deps/impersonate" "${_appdir}/deps/whisper"
  ln -sf /usr/bin/tor "${_appdir}/deps/tor/tor"
  ln -sf /usr/share/tor/geoip "${_appdir}/deps/tor/geoip"
  ln -sf /usr/share/tor/geoip6 "${_appdir}/deps/tor/geoip6"
  ln -sf /usr/bin/curl-impersonate "${_appdir}/deps/impersonate/curl-impersonate"
  ln -sf /usr/bin/whisper-cli "${_appdir}/deps/whisper/whisper-cli.exe"
  ln -sf /usr/bin/whisper-server "${_appdir}/deps/whisper/whisper-server.exe"
  install -Dm644 "${srcdir}/${_model}" "${_appdir}/deps/whisper/${_model}"

  # --- native Cloudflare WARP installer -----------------------------------
  install -Dm755 "${srcdir}/warp-install.sh" "${_appdir}/warp-install.sh"

  # --- AppStream metadata --------------------------------------------------
  install -Dm644 "${srcdir}/ai.larpcode.desktop.dev.metainfo.xml" \
    "${pkgdir}/usr/share/metainfo/ai.larpcode.desktop.dev.metainfo.xml"

  # --- launcher ------------------------------------------------------------
  # Prefer a user-level update installed under ~/.local/share. This lets the
  # in-app updater work without root when pkexec is unavailable.
  install -Dm755 /dev/stdin "${pkgdir}/usr/bin/gambiarra-infinite" <<'EOF'
#!/bin/bash
APPDIR="${GAMBIARRA_APPDIR:-/usr/lib/gambiarra-infinite}"
USER_APP="$HOME/.local/share/gambiarra-infinite/app"
if [[ -f "$USER_APP/main.js" ]]; then
  APPDIR="$USER_APP"
fi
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