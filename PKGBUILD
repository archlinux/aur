# Maintainer: Patrick Northon <northon_patrick3@yahoo.ca>
# Contributor: William Grieshaber <me@zee.li>
# Contributor: Michal Kowalski <kowalski TOD michal TA gmail TOD com>

pkgname=achilles
pkgver=4
pkgrel=1
pkgdesc="An artificial life and evolution simulator that uses Hebbian neural networks and OpenGL/SDL to simulate life in a simplified environment. It is based on Larry Yaeger's PolyWorld idea"
arch=('i686' 'x86_64')
url='https://github.com/mrd/achilles'
license=('GPL-2.0-or-later')
depends=('glu' 'libgl' 'libpng' 'sdl2' 'zlib')
makedepends=('cmake')
source=(
  "${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz"
  "$pkgname"{.svg,.1,.desktop}
  'net.sourceforge.achilles.achilles.metainfo.xml')
sha512sums=('79303a7ca1d5142058d289a34f170cb10c4da0a704fd44fb6f26bf373b2ff7ab73745101f8aab0b506b56afdba26d23cbb79bca6187dfe6840e1ce4e46be8ca9'
            'fe2712d3ebcd281cae81ba3108fcf13efa83e9d4c82adab358dd8caaefef3f12de4e69acd991cbd5d1d7c9e1a121c6e3569726770ee5927f297b96ed26eda1c6'
            'ff428c3741205f2aada2161d6d6eb21dad35f7fbf345176e9a3da13de74e5998ae54a14ebb8adaffc79331183df2e1ef31f9f9e41f9db936b1bd962c4b8af1f4'
            'dcedecdd6b97a639d1a6bef571b1283138cf8182adb183561a1e6d6fff0d95ada663fb95a8d91f97d9ee9445c2fdd05a9c3529050d5ad444b915399fad23574d'
            '5cfc1edd9a296ddb72ed9b93707bace8c93a6cdae39a2d6e559d90b3b5a8916eec055fb14a770d782eba7866b39b47d5a7f440e4396210413d948db8fb3c6ec6')

_srcdir="${pkgname}-${pkgver}"

build() {
  cmake -S "${_srcdir}" -B build -DCMAKE_BUILD_TYPE=None -DCMAKE_INSTALL_PREFIX=/usr
  cmake --build build
}

package() {
  DESTDIR="${pkgdir}" cmake --install build

  for d in usr/share/{doc/$pkgname,icons/hicolor/scalable/apps,applications,man/man1,metainfo} ; do
    install -dm755 "${pkgdir}/$d"
  done

  install -m644 "$_srcdir/"{README,NEWS,ChangeLog,AUTHORS} "$_srcdir/docs/"* -t "${pkgdir}/usr/share/doc/$pkgname"
  install -m644 "$pkgname.1" -t "${pkgdir}/usr/share/man/man1"
  install -m644 "$pkgname.desktop" -t "${pkgdir}/usr/share/applications"
  install -m644 "$pkgname.svg" -t "${pkgdir}/usr/share/icons/hicolor/scalable/apps"
  install -m644 'net.sourceforge.achilles.achilles.metainfo.xml' -t "${pkgdir}/usr/share/metainfo"
}

# vim:set ts=2 sw=2 et:
