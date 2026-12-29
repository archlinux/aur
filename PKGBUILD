# Maintainer: Stefan Schüller <sschueller@techdroid.com>

# Air is published upstream as .deb packages (amd64/arm64) built from
# https://github.com/phnx-im/air. This PKGBUILD repackages the official
# stable .deb; it does not build from source.

pkgname=air-messenger-bin
pkgver=0.29.0
_build=1698
pkgrel=1
pkgdesc='Easy-to-use, secure messenger for 1:1 and group chats'
arch=('x86_64' 'aarch64')
url='https://air.ms'
license=('AGPL-3.0-or-later')
depends=('gtk3')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
# Do not strip: the bundle contains Flutter AOT snapshots and prebuilt libs.
options=('!strip' '!debug')

_upstream="https://packages.air.ms/deb/pool/stable/main"
source=(
  "https://raw.githubusercontent.com/phnx-im/air/v${pkgver}/LICENSES/AGPL-3.0-or-later.txt"
  "https://raw.githubusercontent.com/phnx-im/air/v${pkgver}/app/linux/ms.air.Air.metainfo.xml"
)
source_x86_64=("${_upstream}/air_${pkgver}-${_build}_amd64.deb")
source_aarch64=("${_upstream}/air_${pkgver}-${_build}_arm64.deb")
sha256sums=(
  'd8a6cc31abc16b6748c7a21f21611f5a1ec33f67d22ca23d7da1c19b95496bee'
  '1cb56e23e108c21052168f71c9388048cd6c02df0d59cbc2fec700dd3c7ad03a'
)
sha256sums_x86_64=('393726745b0b59fb442c9ccbacf30afe3087c1b25f69f14aaa904a8087f2b4fc')
sha256sums_aarch64=('1f93b91d012a9a62b61143df68bd44e481a92507fe2f5161df8d69029b56a1d4')

prepare() {
  mkdir -p extracted
  bsdtar -xf data.tar.gz -C extracted

  # The .deb ships /usr/bin/air as an absolute symlink; use a relative one.
  rm -f extracted/usr/bin/air
  ln -s ../lib/air/air extracted/usr/bin/air
}

package() {
  install -d "$pkgdir/usr"
  cp -a extracted/usr/. "$pkgdir/usr/"

  install -Dm644 AGPL-3.0-or-later.txt "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 ms.air.Air.metainfo.xml "$pkgdir/usr/share/metainfo/ms.air.Air.metainfo.xml"
}
