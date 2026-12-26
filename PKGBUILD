# Maintainer: Serena Willis <snw@coherent-logic.com>

pkgname=lorikeem
pkgver=0.99.14
pkgrel=1
# the commit that this version was released from
_commit=8589cc687d11c6fad1f37f422c96df87f1130ac0
pkgdesc='GNU Emacs mode for the M (MUMPS) programming language'
arch=('any')
url='https://git.coherent-logic.com/snw/lorikeem'
# YASnippet is GPL-3.0-or-later
license=('AGPL-3.0-or-later' 'GPL-3.0-or-later')
depends=('emacs' 'bash')
makedepends=('git')
optdepends=('ctags: index of routines for mktags'
            'which: needed by mktags'
            'freem: M implementation to run and debug routines')
conflicts=('freem<0.65.1rc7')
install=lorikeem.install
source=("git+$url.git#commit=$_commit")
sha256sums=('SKIP')

check() {
  cd "$pkgname"
  make check
}

package() {
  cd "$pkgname"
  make install DESTDIR="$pkgdir" PREFIX=/usr
}
