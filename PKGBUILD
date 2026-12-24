# Maintainer: sakezinhaa
pkgname=mommaur
pkgver=1.1.2
pkgrel=1
pkgdesc='Animated Lua TUI for searching and managing AUR packages'
arch=('any')
url='https://github.com/sakezinhaa/mommaur'
license=('MIT')
depends=('lua>=5.4' 'curl' 'git' 'base-devel' 'coreutils' 'tar')
_commit=2216fd8a830688017c04c439007d23166f7199b7
source=("mommaur-${pkgver}.tar.gz::https://github.com/sakezinhaa/mommaur/archive/${_commit}.tar.gz")
sha256sums=('37ed1242f5660892cca0e8851cf61905b36e424404b5692ace6131f8d76449bc')
package() {
  cd "${srcdir}/mommaur-${_commit}"
  install -Dm755 bin-mommaur "${pkgdir}/usr/bin/mommaur"
  install -Dm644 main.lua "${pkgdir}/usr/share/mommaur/main.lua"
  cp -r src "${pkgdir}/usr/share/mommaur/src"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/mommaur/LICENSE"
  install -Dm644 README.md "${pkgdir}/usr/share/doc/mommaur/README.md"
}
