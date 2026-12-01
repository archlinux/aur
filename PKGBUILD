# Maintainer: Eli Fereira <eli@fereira.net>

pkgname=colibri-social-bin
pkgver=0.7.5
pkgrel=1
pkgdesc="Call, chat, and hang out on a platform built for you!"
url="https://github.com/colibri-social/colibri.social"
_rawurl="${url/github.com/raw.githubusercontent.com}/refs/tags/v${pkgver//_/-}"
arch=('x86_64')
license=('MIT')
conflicts=(
  'colibri-social'
  'colibri-social-beta'
)
depends=(
  'webkit2gtk-4.1'
  'gtk3'
  'libsoup3'
  'cairo'
  'glib2'
  'gdk-pixbuf2'
  'hicolor-icon-theme'
  'nspr'
  'nss'
  'alsa-lib'
)
makedepends=(
  'nodejs'
  'pnpm'
  'rust'
  'cargo'
)
source=(
  "${pkgname}-${pkgver//_/-}.tar.gz::${url}/releases/download/v${pkgver//_/-}/Colibri.Social_${pkgver//_/-}_amd64.deb"
  "LICENSE_$pkgver::$_rawurl/LICENSE"
)
sha256sums=(
  'faa60e07123a8f47e8ac0a3bbd3f137d9f3d39edf9e10b008b75529ca8be1d7f'
  'SKIP'
)

prepare() {
  tar -xf data.tar.*
}

package() {
  install -Dm644 "LICENSE_$pkgver" "${pkgdir}/usr/share/licenses/$pkgname/LICENSE"
  cp -a "${srcdir}/usr" "${pkgdir}/"

  # Disable autoupdates
  sed -i 's/Exec=colibri-social/Exec=colibri-social --no-update-check/' "${pkgdir}/usr/share/applications/Colibri Social.desktop"
}
