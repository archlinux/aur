pkgname=opencode-git-bin
pkgver=2.7.0.r260.gf755ba3
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r260.gf755ba3-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r260.gf755ba3/opencode-git-2.7.0.r260.gf755ba3-1-x86_64.pkg.tar.zst")
sha256sums=('7fbfd3cf25274728084ae7d1434dc86cbd010af3ee57204a9c2c10080dbf6880')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r260.gf755ba3-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
