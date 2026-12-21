# Maintainer: Salvatore Cirasa <info at cirasa dot dev>

pkgname=gitilla-bin
_pkgname=gitilla
pkgver=0.7.9
pkgrel=1
pkgdesc='Fast, keyboard-friendly desktop Git client built with Tauri, React, and Rust (prebuilt binary)'
arch=('x86_64')
url='https://github.com/gitilla/gitilla'
license=('GPL-3.0-only')
depends=(
  'cairo'
  'dbus'
  'gcc-libs'
  'gdk-pixbuf2'
  'git'
  'glib2'
  'glibc'
  'gtk3'
  'libsoup3'
  'webkit2gtk-4.1'
)
provides=("${_pkgname}=${pkgver}")
conflicts=("${_pkgname}")
# The upstream binary is already stripped
options=('!strip')
source=("${pkgname}-${pkgver}.deb::${url}/releases/download/v${pkgver}/Gitilla_${pkgver}_amd64.deb"
  "LICENSE-${pkgver}::https://raw.githubusercontent.com/gitilla/gitilla/v${pkgver}/LICENSE")
noextract=("${pkgname}-${pkgver}.deb")
sha256sums=('50ce9bfa923d6c4257478bf772248605e7350930e28e045e636e6cb16a3a243a'
  '3972dc9744f6499f0f9b2dbf76696f2ae7ad8af9b23dde66d6af86c9dfb36986')

prepare() {
  # A .deb is an ar archive: pull out data.tar.gz, then unpack it
  mkdir -p deb data
  bsdtar -xf "${pkgname}-${pkgver}.deb" -C deb data.tar.gz
  bsdtar -xf deb/data.tar.gz -C data

  # Upstream ships an empty "Categories=" key, which is invalid for menu entries
  sed -i 's/^Categories=.*/Categories=Development;/' data/usr/share/applications/Gitilla.desktop
}

package() {
  install -Dm755 data/usr/bin/gitilla "${pkgdir}/usr/bin/gitilla"

  install -Dm644 data/usr/share/applications/Gitilla.desktop "${pkgdir}/usr/share/applications/gitilla.desktop"

  install -Dm644 data/usr/share/icons/hicolor/32x32/apps/gitilla.png "${pkgdir}/usr/share/icons/hicolor/32x32/apps/gitilla.png"
  install -Dm644 data/usr/share/icons/hicolor/128x128/apps/gitilla.png "${pkgdir}/usr/share/icons/hicolor/128x128/apps/gitilla.png"
  # Upstream names this directory "256x256@2" (a 256x256 PNG): install it as a plain 256x256 icon
  install -Dm644 'data/usr/share/icons/hicolor/256x256@2/apps/gitilla.png' "${pkgdir}/usr/share/icons/hicolor/256x256/apps/gitilla.png"

  install -Dm644 "LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
