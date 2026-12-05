# Maintainer: Nico <d3sox at protonmail dot com>
# Contributor: Liviu Cristian Mirea-Ghiban <liviu dot mirea at wecodepixels dot com>
pkgname=heidisql
epoch=1
pkgver=12.23
pkgrel=1
pkgdesc="HeidiSQL Shared files: wrapper script, locale/ini files, documentation (install a provider of your choice for heidisql-client to use it)"
arch=(any)
url="https://www.heidisql.com/"
license=('GPL-2.0-or-later')
optdepends=('heidisql-qt6: Qt6 variant'
            'heidisql-gtk2: GTK2 variant')
install=heidisql.install

source=(
  "https://github.com/HeidiSQL/HeidiSQL/archive/v${pkgver}.tar.gz"
  # compiled translations matching this release
  "heidisql_${pkgver}_amd64.deb::https://github.com/HeidiSQL/HeidiSQL/releases/download/v${pkgver}/heidisql_${pkgver}_amd64.deb"
  heidisql
)
sha256sums=('a0d32359d534cf1a58d2dbb9fde12ced38b81a0aa7a1bc15a7c89e4b38bbd372'
            'c1937edbe96d1e82d1eb51569e1e1dd05b2a9deb505bdc5fe80bb9fd46fc2c87'
            'fd0cdbd8e0c1b2724c5cfe9f47bfdcd1ceac2e8ddf9a2986263a632abdc8fa57')

prepare() {
  mkdir -p deb
  bsdtar -xf data.tar.gz -C deb ./usr/share/heidisql/locale
}

package() {
  cd "${srcdir}/HeidiSQL-${pkgver}"
  
  # Install shared locale files
  install -Dm644 -t "${pkgdir}/usr/share/heidisql/locale" "${srcdir}"/deb/usr/share/heidisql/locale/*.mo
  
  # Install shared ini files
  mkdir -p "${pkgdir}/usr/share/heidisql"
  install -Dm644 extra/ini/*.ini "${pkgdir}/usr/share/heidisql/"

  # Install icon
  install -Dm644 res/deb-package-icon.png "${pkgdir}/usr/share/pixmaps/heidisql.png"
  
  # Install documentation
  mkdir -p "${pkgdir}/usr/share/doc/heidisql"
  install -Dm644 README.md "${pkgdir}/usr/share/doc/heidisql/"
  install -Dm644 LICENSE "${pkgdir}/usr/share/doc/heidisql/"
  install -Dm644 package-skeleton/usr/share/doc/heidisql/copyright "${pkgdir}/usr/share/doc/heidisql/"

  # Install wrapper script that selects the appropriate variant
  install -Dm755 "${srcdir}/heidisql" "${pkgdir}/usr/bin/heidisql"
}
