# Maintainer: Serena Willis <snw@coherent-logic.com>

pkgname=lorikeem
pkgver=0.99.15
pkgrel=1
# the commit that this version was released from
_commit=7cb481006fffcefa9a135945a0f726f3854df043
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
