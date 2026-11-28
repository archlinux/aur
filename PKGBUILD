# Maintainer: Anty0 <anty150 at gmail dot com>

pkgname='updaurpkg-git'
_pkgname='updaurpkg'
pkgver=6.7008b21
pkgrel=1
pkgdesc="Simple tool to automatize checking for upstream updates of arch linux user repository packages"
arch=('any')
url="https://github.com/Anty0/updaurpkg"
license=('GPL-2.0-only')
depends=('bash' 'curl' 'git' 'jq' 'pacman-contrib')
optdepends=('nvchecker: nvchecker source type')
makedepends=('git')
provides=('updaurpkg')
conflicts=('updaurpkg')
source=('git+https://github.com/Anty0/updaurpkg')
sha512sums=('SKIP')

pkgver() {
  cd "$srcdir/$_pkgname"
  printf "%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

package() {
  cd "$srcdir/$_pkgname"
  install -D -m755 updaurpkg "${pkgdir}/usr/bin/updaurpkg"
  install -D -m644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
