# Maintainer: nightranger73

_pkgname=telebento
pkgname=${_pkgname}-git
pkgver=1.5.0.r116.g9c95e36
pkgrel=1
pkgdesc="10-foot TV launcher built in Lazarus/FPC (Qt6) with native Live TV/IPTV, remote, built-in gamepad mouse, and PWA support"
arch=('x86_64' 'aarch64')
url="https://github.com/nightranger73/TeleBento"
license=('CC0-1.0')
depends=('qt6pas' 'qt6-base' 'libx11' 'hicolor-icon-theme' 'mpv')
makedepends=('git' 'fpc' 'lazarus-qt6')
optdepends=(
  'curl: HTTPS PWA icon and cover fetching (falls back to wget if absent)'
  'librsvg: SVG icon rendering for Linux .desktop entries'
  'libcec: TV remote control via HDMI-CEC (cec-client)'
  'libxtst: built-in gamepad mouse & keyboard emulation on X11'
  'wireplumber: Quick Menu volume & audio output control via wpctl'
  'libpulse: UI navigation sound effects (PulseAudio / PipeWire-Pulse)'
  'pipewire-audio: UI navigation sound effects via pw-play'
  'alsa-utils: fallback UI navigation sound effects via aplay'
  'xdotool: Virtual Keyboard text injection into browsers on X11'
  'wtype: Virtual Keyboard text injection into browsers on Wayland (Sway/Hyprland)'
  'ydotool: Virtual Keyboard text injection on Wayland GNOME/KDE'
  'layer-shell-qt: native Wayland overlay positioning for Quick Menu & Virtual Keyboard over PWAs (Niri, Plasma, Hyprland, Sway)'
)
provides=("${_pkgname}")
conflicts=("${_pkgname}" 'playontv' 'playontv-git')
replaces=('playontv' 'playontv-git')
options=('!debug')
source=("${_pkgname}::git+https://github.com/nightranger73/TeleBento.git")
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
  if [ -z "${_appver}" ] && [ -f version.inc ]; then
    _appver=$(sed -n "s/.*APP_VERSION = '\([^']*\)'.*/\1/p" version.inc | head -n 1)
  fi
  [ -z "${_appver}" ] && _appver="1.6.0"
  printf "const\n  APP_VERSION = '%s';\n  GITHUB_REPO = 'nightranger73/TeleBento';\n" "${_appver}" > version.inc
  mkdir -p "${srcdir}/lazconfig"

  if ! lazbuild -B \
    --lazarusdir=/usr/lib/lazarus \
    --primary-config-path="${srcdir}/lazconfig" \
    --widgetset=qt6 \
    --build-mode=Release \
    TeleBento.lpi; then
    echo "Prebuilt LCL/Qt6 units in /usr/lib/lazarus are out of sync with FPC ($(fpc -iV)); rebuilding Lazarus LCL packages locally..."
    local _target _lazlocal _entry _base
    _target="$(fpc -iTP)-$(fpc -iTO)"
    _lazlocal="${srcdir}/lazarus-local"
    rm -rf "${_lazlocal}" "${srcdir}/lazconfig-local"
    mkdir -p "${_lazlocal}/components" "${srcdir}/lazconfig-local"

    for _entry in /usr/lib/lazarus/*; do
      _base="${_entry##*/}"
      case "${_base}" in
        packager|components|lcl) ;;
        *) ln -s "${_entry}" "${_lazlocal}/${_base}" ;;
      esac
    done
    for _entry in /usr/lib/lazarus/components/*; do
      _base="${_entry##*/}"
      case "${_base}" in
        lazutils|freetype) cp -a "${_entry}" "${_lazlocal}/components/${_base}" ;;
        *) ln -s "${_entry}" "${_lazlocal}/components/${_base}" ;;
      esac
    done
    cp -a /usr/lib/lazarus/packager "${_lazlocal}/packager"
    cp -a /usr/lib/lazarus/lcl "${_lazlocal}/lcl"
    chmod -R u+w "${_lazlocal}/packager" "${_lazlocal}/components/lazutils" "${_lazlocal}/lcl"
    if [ -d "${_lazlocal}/components/freetype" ]; then
      chmod -R u+w "${_lazlocal}/components/freetype"
    fi

    if [ -f "${_lazlocal}/packager/registration/fcl.lpk" ]; then
      rm -rf "${_lazlocal}/packager/units/${_target}"/*
      lazbuild -B --lazarusdir="${_lazlocal}" --primary-config-path="${srcdir}/lazconfig-local" --widgetset=qt6 "${_lazlocal}/packager/registration/fcl.lpk"
    fi
    if [ -f "${_lazlocal}/components/lazutils/lazutils.lpk" ]; then
      rm -rf "${_lazlocal}/components/lazutils/lib/${_target}"/*
      lazbuild -B --lazarusdir="${_lazlocal}" --primary-config-path="${srcdir}/lazconfig-local" --widgetset=qt6 "${_lazlocal}/components/lazutils/lazutils.lpk"
    fi
    if [ -f "${_lazlocal}/components/freetype/freetypelaz.lpk" ] || [ -f "${_lazlocal}/components/freetype/lazfreetype.lpk" ]; then
      rm -rf "${_lazlocal}/components/freetype/lib/${_target}"/*
      if [ -f "${_lazlocal}/components/freetype/freetypelaz.lpk" ]; then
        lazbuild -B --lazarusdir="${_lazlocal}" --primary-config-path="${srcdir}/lazconfig-local" --widgetset=qt6 "${_lazlocal}/components/freetype/freetypelaz.lpk"
      fi
      if [ -f "${_lazlocal}/components/freetype/lazfreetype.lpk" ]; then
        lazbuild -B --lazarusdir="${_lazlocal}" --primary-config-path="${srcdir}/lazconfig-local" --widgetset=qt6 "${_lazlocal}/components/freetype/lazfreetype.lpk"
      fi
    fi
    if [ -f "${_lazlocal}/lcl/lclbase.lpk" ]; then
      rm -f "${_lazlocal}/lcl/units/${_target}"/*.ppu "${_lazlocal}/lcl/units/${_target}"/*.o "${_lazlocal}/lcl/units/${_target}"/*.compiled
      lazbuild -B --lazarusdir="${_lazlocal}" --primary-config-path="${srcdir}/lazconfig-local" --widgetset=qt6 "${_lazlocal}/lcl/lclbase.lpk"
    fi
    if [ -f "${_lazlocal}/lcl/interfaces/lcl.lpk" ]; then
      rm -rf "${_lazlocal}/lcl/units/${_target}/qt6"/*
      lazbuild -B --lazarusdir="${_lazlocal}" --primary-config-path="${srcdir}/lazconfig-local" --widgetset=qt6 "${_lazlocal}/lcl/interfaces/lcl.lpk"
    fi

    rm -rf "lib/${_target}"
    lazbuild -B \
      --lazarusdir="${_lazlocal}" \
      --primary-config-path="${srcdir}/lazconfig-local" \
      --widgetset=qt6 \
      --build-mode=Release \
      TeleBento.lpi
  fi
}

package() {
  cd "${srcdir}/${_pkgname}"

  install -Dm755 bin/TeleBento "${pkgdir}/usr/bin/${_pkgname}"

  if [ -d assets ]; then
    find assets -type f -exec install -Dm644 {} "${pkgdir}/usr/share/${_pkgname}/{}" \;
  fi

  if [ -d locales ]; then
    find locales -type f -exec install -Dm644 {} "${pkgdir}/usr/share/${_pkgname}/{}" \;
  fi

  install -Dm644 packaging/linux/telebento.desktop \
    "${pkgdir}/usr/share/applications/${_pkgname}.desktop"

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

  if [ -f LICENSE.txt ]; then
    install -Dm644 LICENSE.txt \
      "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.txt"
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
