# Maintainer: nightranger73

_pkgname=playontv
pkgname=${_pkgname}-git
pkgver=0.9.9.2.r44.g0000000
pkgrel=1
pkgdesc="10-foot TV launcher built in Lazarus/FPC (Qt6) with remote, built-in gamepad mouse, and PWA support"
arch=('x86_64' 'aarch64')
url="https://github.com/nightranger73/PlayOnTV"
license=('MIT')
depends=('qt6pas' 'qt6-base' 'libx11' 'hicolor-icon-theme')
makedepends=('git' 'fpc' 'lazarus-qt6')
optdepends=(
  'curl: HTTPS PWA icon and cover fetching (falls back to wget if absent)'
  'librsvg: SVG icon rendering for Linux .desktop entries'
  'libcec: TV remote control via HDMI-CEC (cec-client)'
  'libxtst: built-in gamepad mouse & keyboard emulation on X11'
  'libpulse: UI navigation sound effects (PulseAudio / PipeWire-Pulse)'
  'pipewire-audio: UI navigation sound effects via pw-play'
  'alsa-utils: fallback UI navigation sound effects via aplay'
  'xdotool: Virtual Keyboard text injection into browsers on X11'
  'wtype: Virtual Keyboard text injection into browsers on Wayland (Sway/Hyprland)'
  'ydotool: Virtual Keyboard text injection on Wayland GNOME/KDE'
)
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!debug')
source=("${_pkgname}::git+https://github.com/nightranger73/PlayOnTV.git")
sha256sums=('SKIP')

pkgver() {
  cd "${srcdir}/${_pkgname}"
  local _tag _rev _hash
  _tag=$(git describe --tags --abbrev=0 2>/dev/null | sed 's/^v//;s/-/./g')
  _rev=$(git rev-list --count HEAD)
  _hash=$(git rev-parse --short=7 HEAD)
  if [ -n "${_tag}" ]; then
    printf "%s.r%s.g%s" "${_tag}" "${_rev}" "${_hash}"
  else
    printf "r%s.%s" "${_rev}" "${_hash}"
  fi
}

build() {
  cd "${srcdir}/${_pkgname}"
  local _appver
  _appver=$(git describe --tags --abbrev=0 2>/dev/null | sed 's/^v//')
  [ -z "${_appver}" ] && _appver="${pkgver}"
  printf "const\n  APP_VERSION = '%s';\n  GITHUB_REPO = 'nightranger73/PlayOnTV';\n" "${_appver}" > version.inc
  mkdir -p "${srcdir}/lazconfig"
  lazbuild -B \
    --lazarusdir=/usr/lib/lazarus \
    --primary-config-path="${srcdir}/lazconfig" \
    --widgetset=qt6 \
    --build-mode=Release \
    PlayOnTV.lpi
}

package() {
  cd "${srcdir}/${_pkgname}"

  install -Dm755 bin/PlayOnTV "${pkgdir}/usr/bin/${_pkgname}"

  if [ -d assets ]; then
    find assets -type f -exec install -Dm644 {} "${pkgdir}/usr/share/${_pkgname}/{}" \;
  fi

  if [ -d locales ]; then
    find locales -type f -exec install -Dm644 {} "${pkgdir}/usr/share/${_pkgname}/{}" \;
  fi

  install -Dm644 packaging/linux/playontv.desktop \
    "${pkgdir}/usr/share/applications/${_pkgname}.desktop"

  if [ -f packaging/linux/playontv-autostart.desktop ]; then
    install -Dm644 packaging/linux/playontv-autostart.desktop \
      "${pkgdir}/etc/xdg/autostart/${_pkgname}.desktop"
  fi

  if [ -f launcher_config.json ]; then
    install -Dm644 launcher_config.json \
      "${pkgdir}/usr/share/${_pkgname}/launcher_config.json"
  fi

  if [ -f GAMEPAD_MOUSE_CHEATSHEET.md ]; then
    install -Dm644 GAMEPAD_MOUSE_CHEATSHEET.md \
      "${pkgdir}/usr/share/${_pkgname}/GAMEPAD_MOUSE_CHEATSHEET.md"
  fi

  if [ -f README.md ]; then
    install -Dm644 README.md \
      "${pkgdir}/usr/share/doc/${_pkgname}/README.md"
  fi

  if [ -f LICENSE ]; then
    install -Dm644 LICENSE \
      "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  fi

  if [ -f packaging/linux/icon.png ]; then
    install -Dm644 packaging/linux/icon.png \
      "${pkgdir}/usr/share/icons/hicolor/256x256/apps/${_pkgname}.png"
  elif [ -f assets/app_icon.png ]; then
    install -Dm644 assets/app_icon.png \
      "${pkgdir}/usr/share/icons/hicolor/256x256/apps/${_pkgname}.png"
  fi

  if [ -f packaging/linux/icon.svg ]; then
    install -Dm644 packaging/linux/icon.svg \
      "${pkgdir}/usr/share/icons/hicolor/scalable/apps/${_pkgname}.svg"
  elif [ -f assets/app_icon.svg ]; then
    install -Dm644 assets/app_icon.svg \
      "${pkgdir}/usr/share/icons/hicolor/scalable/apps/${_pkgname}.svg"
  fi
}