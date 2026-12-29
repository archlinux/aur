pkgname=opencode-git-bin
pkgver=2.6.7.r679.g0d4c90b
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r679.g0d4c90b-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r679.g0d4c90b/opencode-git-2.6.7.r679.g0d4c90b-1-x86_64.pkg.tar.zst")
sha256sums=('cd492e7585ae2ff1917f9ecb1e24a246be56148cfd456e8420779ea247308377')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r679.g0d4c90b-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
