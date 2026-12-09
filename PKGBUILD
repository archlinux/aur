# Maintainer: Mikko Tuomikoski <me AT snoozyman DOT eu>

pkgname=mycel-bin
_pkgname=mycel
pkgver=0.3.0
pkgrel=1
pkgdesc="A Typst-native workspace for notes and documents (prebuilt)"
arch=('x86_64')
url="https://github.com/getmycel/mycel"
license=('AGPL-3.0-or-later')
depends=(
  'cairo'
  'dbus'
  'gdk-pixbuf2'
  'glib2'
  'glibc'
  'gtk3'
  'hicolor-icon-theme'
  'libgcc'
  'libsoup3'
  'wayland'
  'webkit2gtk-4.1'
  'xdg-desktop-portal'
)
optdepends=(
  'xdg-desktop-portal-kde: native file dialogs on KDE Plasma'
  'xdg-desktop-portal-gnome: native file dialogs on GNOME'
  'xdg-desktop-portal-gtk: file dialogs on other desktops'
)
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
source=("${_pkgname}-${pkgver}-amd64.deb::${url}/releases/download/v${pkgver}/Mycel_${pkgver}_amd64.deb"
        "LICENSE-${pkgver}::https://raw.githubusercontent.com/getmycel/mycel/v${pkgver}/LICENSE")
noextract=("${_pkgname}-${pkgver}-amd64.deb")
sha256sums=('b99319b20431d6ba7e8657ad006ad09abe6170c5bb36f0b278f86489c56df3f8'
            'd8a6cc31abc16b6748c7a21f21611f5a1ec33f67d22ca23d7da1c19b95496bee')

prepare() {
  mkdir -p deb
  bsdtar -xf "${_pkgname}-${pkgver}-amd64.deb" -C deb data.tar.gz
  bsdtar -xf deb/data.tar.gz -C deb
}

package() {
  cd deb

  install -Dm755 usr/bin/mycel-app "${pkgdir}/usr/bin/mycel-app"
  # The deb build would offer in-app updates through dpkg. Mark it as an
  # unknown bundle (same length) so the app leaves updating to pacman.
  sed -i 's/__TAURI_BUNDLE_TYPE_VAR_DEB/__TAURI_BUNDLE_TYPE_VAR_UNK/' \
    "${pkgdir}/usr/bin/mycel-app"

  install -Dm644 usr/share/applications/Mycel.desktop \
    "${pkgdir}/usr/share/applications/mycel.desktop"
  install -Dm644 usr/share/mime/packages/mycel.xml \
    "${pkgdir}/usr/share/mime/packages/mycel.xml"
  install -Dm644 usr/share/thumbnailers/mycel.thumbnailer \
    "${pkgdir}/usr/share/thumbnailers/mycel.thumbnailer"

  local size
  for size in 32x32 128x128; do
    install -Dm644 "usr/share/icons/hicolor/${size}/apps/mycel-app.png" \
      "${pkgdir}/usr/share/icons/hicolor/${size}/apps/mycel-app.png"
  done
  # Upstream puts the 256 px icon in "256x256@2", which no icon theme reads.
  install -Dm644 usr/share/icons/hicolor/256x256@2/apps/mycel-app.png \
    "${pkgdir}/usr/share/icons/hicolor/256x256/apps/mycel-app.png"

  install -Dm644 "${srcdir}/LICENSE-${pkgver}" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
