# Maintainer: hotline1337 <denuvo at tuta dot io>

pkgname=openbot-bin
pkgver=0.98.1
pkgrel=1
pkgdesc="Local-first desktop workspace for persistent AI teammates"
arch=("x86_64" "aarch64")
url="https://openbot.run"
license=("PolyForm-Noncommercial-1.0.0")
depends=(
  "alsa-lib"
  "at-spi2-core"
  "cairo"
  "dbus"
  "expat"
  "glib2"
  "glibc"
  "gtk3"
  "hicolor-icon-theme"
  "libcups"
  "libgcc"
  "libsecret"
  "libstdc++"
  "libx11"
  "libxcb"
  "libxcomposite"
  "libxdamage"
  "libxext"
  "libxfixes"
  "libxi"
  "libxkbcommon"
  "libxrandr"
  "libxss"
  "mesa"
  "nspr"
  "nss"
  "pango"
  "systemd-libs"
  "xdg-utils"
)
makedepends=(
  "7zip"
  "desktop-file-utils"
  "imagemagick"
)
optdepends=(
  "bubblewrap: sandbox for Codex agents"
  "git: repository cloning for Hermes agent installer"
  "gnome-keyring: Secret Service storage when no other provider is running"
  "libappindicator: system tray integration"
  "libatomic: Node.js runtime for Hermes agent installer"
  "libevdev: upstream x86_64 remote-desktop runtime"
  "libnotify: desktop notifications"
  "libpulse: upstream x86_64 remote-desktop runtime"
  "libva: upstream x86_64 remote-desktop runtime"
  "libxtst: upstream x86_64 remote-desktop runtime"
  "nodejs: Local scripts API command-line client"
  "numactl: upstream x86_64 remote-desktop runtime"
  "socat: workspace isolation for Claude agents"
)
provides=(
  "openbot=${pkgver}"
  "openbot-desktop=${pkgver}"
  "openbot-cli=${pkgver}"
  "openbot-bin=${pkgver}"
)
conflicts=(
  "openbot-bin"
  "openbot-desktop"
  "openbot-cli"
)
options=("!strip" "!debug")

_github="https://github.com/nightly-labs/openbot"
_raw="https://raw.githubusercontent.com/nightly-labs/openbot"
_icons=(16 22 24 32 48 64 128 256 512)

source=(
  "openbot-LICENSE-${pkgver}::${_raw}/v${pkgver}/LICENSE"
  "openbot-NOTICE-${pkgver}::${_raw}/v${pkgver}/NOTICE"
)
source_x86_64=(
  "OpenBot-${pkgver}-x86_64.AppImage::${_github}/releases/download/v${pkgver}/OpenBot-${pkgver}-x86_64.AppImage"
)
source_aarch64=(
  "OpenBot-${pkgver}-arm64.AppImage::${_github}/releases/download/v${pkgver}/OpenBot-${pkgver}-arm64.AppImage"
)
noextract=(
  "OpenBot-${pkgver}-x86_64.AppImage"
  "OpenBot-${pkgver}-arm64.AppImage"
)
b2sums=('be7e2f7213f7ff6da53ad0557d9b4cd8028a85295f79efeec460e9a0d373612f241bf9cdfa3084181e4c40f36cbcf77a4ffd6241d454f5f20cf3c2446036f2bf'
        'fbca273c900276f50194b5cf9b20d7d292e503d30b8cb7aa26492f611f7c8429026c1a34aef7d9237c6ca29e1a45fb7eea1304858acd17920d8dd75951ee4963')
b2sums_x86_64=('98ffeda2dbe4b29f8a58f432117efde168b62b967b1d007b0fb1a8c5bfcbe772452157255ac400349f8cb7970ce52dbc81d044af86b984e98d4d0251b39799bb')
b2sums_aarch64=('23ab0921e01e6b12098a7574096e54fe6f45d891c1dc465360ff617b297d2a8478e23ad9ad8909137b025e4dae4bef3ac8eed560ce6e60a1c649aa49a8c0d433')

prepare() {
  local -A _arch_map=([x86_64]="x86_64" [aarch64]="arm64")
  local -r _image_arch="${_arch_map[${CARCH}]:?unsupported architecture: ${CARCH}}"

  rm -rf -- "app"
  7z x -y -bd -bso0 -o"app" -- "OpenBot-${pkgver}-${_image_arch}.AppImage"

  # FreeDesktop entry conformance: sanitize Exec key
  desktop-file-edit --set-exec="openbot %U" "app/openbot.desktop"

  # Asynchronously scale upstream master icon into standard hicolor buckets
  local -i _size
  for _size in "${_icons[@]}"; do
    magick "app/openbot.png" -resize "${_size}x${_size}" -strip "PNG32:icon-${_size}.png" &
  done
  wait

  # Prune upstream AppImage runtime artifacts
  rm -rf -- app/{usr,AppRun,.DirIcon,openbot.png}
}

check() {
  # Specification conformance: validate modified desktop entry
  desktop-file-validate "app/openbot.desktop"

  # Invariant: Chromium sandbox must remain intact
  ! grep -qF -- '--no-sandbox' "app/openbot.desktop" || return 1

  local -A _driver_map=([x86_64]="x64" [aarch64]="arm64")
  local -r _cua_arch="${_driver_map[${CARCH}]:?unsupported architecture: ${CARCH}}"

  local -a _executables=(
    "app/openbot"
    "app/resources/cua-driver/linux/${_cua_arch}/cua-driver"
  )
  local -a _payloads=(
    "app/resources/app.asar"
    "app/resources/cli/openbot-cli.mjs"
    "app/resources/voice/runtime/libonnxruntime.so"
    "app/resources/voice/runtime/sherpa-onnx.node"
  )

  local _bin
  for _bin in "${_executables[@]}"; do
    [[ -x "${_bin}" ]] || {
      printf >&2 "Assertion failed: executable binary missing or non-executable: %s\n" "${_bin}"
      return 1
    }
  done

  local _payload
  for _payload in "${_payloads[@]}"; do
    [[ -s "${_payload}" ]] || {
      printf >&2 "Assertion failed: critical payload missing or zero-sized: %s\n" "${_payload}"
      return 1
    }
  done

  local -i _size
  for _size in "${_icons[@]}"; do
    [[ -s "icon-${_size}.png" ]] || {
      printf >&2 "Assertion failed: missing generated icon: icon-%d.png\n" "${_size}"
      return 1
    }
  done
}

package() {
  install -dm755 "${pkgdir}/opt/openbot"
  install -dm755 "${pkgdir}/usr/bin"

  # Application bundle
  cp -dr --preserve=mode,timestamps app/. "${pkgdir}/opt/openbot/"

  # Desktop integration
  install -Dm644 "app/openbot.desktop" "${pkgdir}/usr/share/applications/openbot.desktop"

  # Standard hicolor icons
  local -i _size
  for _size in "${_icons[@]}"; do
    install -Dm644 "icon-${_size}.png" \
      "${pkgdir}/usr/share/icons/hicolor/${_size}x${_size}/apps/openbot.png"
  done

  # Licenses
  install -Dm644 "openbot-LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "openbot-NOTICE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/NOTICE"

  # Prune redundant desktop file from application directory
  rm -f -- "${pkgdir}/opt/openbot/openbot.desktop"

  # Single-pass permission normalization for directories, shared objects, and native addons
  find "${pkgdir}/opt/openbot" \
    -type d -exec chmod 755 -- {} + \
    -o -type f \( -name '*.so*' -o -name '*.node' \) -exec chmod 755 -- {} +

  # SUID sandbox requirements for Chromium zygote process
  chmod 4755 -- "${pkgdir}/opt/openbot/chrome-sandbox"

  # CLI helper executable permissions
  chmod 755 -- "${pkgdir}/opt/openbot/resources/cli/openbot-cli.mjs"

  # Binary and CLI symlinks
  ln -sf -- /opt/openbot/resources/cli/openbot-cli.mjs "${pkgdir}/usr/bin/openbot-cli"
  ln -sf -- /opt/openbot/openbot "${pkgdir}/usr/bin/openbot"
  ln -sf -- /opt/openbot/openbot "${pkgdir}/usr/bin/openbot-desktop"
}
