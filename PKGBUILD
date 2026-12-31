# Maintainer: Sphekes <sphekes@outlook.com>

pkgname=edex-ui-revive-bin
_pkgname=edex-ui-revive
pkgver=3.0.0
pkgrel=2
pkgdesc='Modernized sci-fi fullscreen terminal emulator and system monitor (prebuilt)'
arch=('x86_64' 'aarch64')
url='https://github.com/Sphekes/edex-ui-revive'
license=('GPL-3.0-only')
depends=(
  'alsa-lib'
  'at-spi2-core'
  'bash'
  'cairo'
  'dbus'
  'expat'
  'glib2'
  'glibc'
  'gtk3'
  'hicolor-icon-theme'
  'libcups'
  'libgcc'
  'libstdc++'
  'libx11'
  'libxcb'
  'libxcomposite'
  'libxdamage'
  'libxext'
  'libxfixes'
  'libxkbcommon'
  'libxrandr'
  'mesa'
  'nspr'
  'nss'
  'pango'
  'systemd-libs'
)
checkdepends=('desktop-file-utils')
optdepends=(
  'noto-fonts-cjk: Chinese, Japanese and Korean glyph fallback'
  'xdg-utils: opening external URLs and files'
)
provides=("${_pkgname}=${pkgver}" 'edex-ui')
conflicts=("${_pkgname}" 'edex-ui')
options=('!strip' '!debug')

_license="${_pkgname}-${pkgver}-LICENSE"
source=(
  'edex-ui'
  "${_license}::https://raw.githubusercontent.com/Sphekes/edex-ui-revive/v${pkgver}/LICENSE"
)
source_x86_64=(
  "${_pkgname}-${pkgver}-${pkgrel}-amd64.deb::${url}/releases/download/v${pkgver}/eDEX-UI-Linux-amd64.deb"
)
source_aarch64=(
  "${_pkgname}-${pkgver}-${pkgrel}-arm64.deb::${url}/releases/download/v${pkgver}/eDEX-UI-Linux-arm64.deb"
)
noextract=(
  "${_pkgname}-${pkgver}-${pkgrel}-amd64.deb"
  "${_pkgname}-${pkgver}-${pkgrel}-arm64.deb"
)
sha256sums=(
  'c7a0aa21111f275417cfbe22102b6ae24d78d6c79d8ca34bf64a9febb92e074a'
  'c61f12da7cdad526bdcbed47a4c0a603e60dbbfdaf8b66933cd088e9132c303f'
)
sha256sums_x86_64=(
  '47902bb920e7002bb890caa814cb9c4cbb946aa079f64cc1aa401a3ca83f6a3f'
)
sha256sums_aarch64=(
  '920347f635da3a05f0fe78766e38e097910d2371f77f6b739129f9e033fd6a30'
)

prepare() {
  local deb_arch deb_file
  case "${CARCH}" in
    x86_64) deb_arch=amd64 ;;
    aarch64) deb_arch=arm64 ;;
    *)
      printf 'Unsupported architecture: %s\n' "${CARCH}" >&2
      return 1
      ;;
  esac
  deb_file="${_pkgname}-${pkgver}-${pkgrel}-${deb_arch}.deb"

  rm -rf deb extracted
  mkdir -p deb extracted
  bsdtar -xf "${deb_file}" -C deb
  bsdtar --no-same-owner -xf deb/data.tar.* -C extracted

  sed \
    -e 's|^Exec=.*|Exec=/usr/bin/edex-ui %U|' \
    -e 's|^Comment=.*|Comment=A science fiction desktop running everywhere.|' \
    -e 's|^Categories=.*|Categories=System;TerminalEmulator;|' \
    extracted/usr/share/applications/edex-ui.desktop > edex-ui.desktop
}

check() {
  desktop-file-validate edex-ui.desktop
  grep -qx 'Exec=/usr/bin/edex-ui %U' edex-ui.desktop
  test -x extracted/opt/eDEX-UI/edex-ui
  test -f extracted/opt/eDEX-UI/resources/app.asar
  test -f extracted/opt/eDEX-UI/resources/app.asar.unpacked/node_modules/node-pty/build/Release/pty.node
  test -f extracted/usr/share/icons/hicolor/256x256/apps/edex-ui.png
}

package() {
  install -dm755 "${pkgdir}/usr/lib/${_pkgname}"
  cp -a --no-preserve=ownership extracted/opt/eDEX-UI/. "${pkgdir}/usr/lib/${_pkgname}/"

  # Remove Debian/Ubuntu-specific metadata, duplicated license files, and non-Linux prebuilds.
  rm -rf \
    "${pkgdir}/usr/lib/${_pkgname}/resources/apparmor-profile" \
    "${pkgdir}/usr/lib/${_pkgname}/resources/package-type" \
    "${pkgdir}/usr/lib/${_pkgname}/resources/app-update.yml" \
    "${pkgdir}/usr/lib/${_pkgname}/resources/app.asar.unpacked/node_modules/node-pty/prebuilds/darwin-"* \
    "${pkgdir}/usr/lib/${_pkgname}/resources/app.asar.unpacked/node_modules/node-pty/prebuilds/win32-"* \
    "${pkgdir}/usr/lib/${_pkgname}/LICENSE.electron.txt" \
    "${pkgdir}/usr/lib/${_pkgname}/LICENSES.chromium.html"
  rmdir --ignore-fail-on-non-empty \
    "${pkgdir}/usr/lib/${_pkgname}/resources/app.asar.unpacked/node_modules/node-pty/prebuilds" 2>/dev/null || true

  install -Dm755 edex-ui "${pkgdir}/usr/bin/edex-ui"
  install -Dm644 edex-ui.desktop "${pkgdir}/usr/share/applications/edex-ui.desktop"

  local icon rel
  for icon in extracted/usr/share/icons/hicolor/*/apps/edex-ui.png; do
    rel="${icon#extracted/}"
    install -Dm644 "${icon}" "${pkgdir}/${rel}"
  done

  install -Dm644 "${_license}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 extracted/opt/eDEX-UI/LICENSE.electron.txt \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.electron.txt"
  install -Dm644 extracted/opt/eDEX-UI/LICENSES.chromium.html \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSES.chromium.html"
}
