pkgname=opencode-git-bin
pkgver=2.7.0.r246.ge5dcffd
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r246.ge5dcffd-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r246.ge5dcffd/opencode-git-2.7.0.r246.ge5dcffd-1-x86_64.pkg.tar.zst")
sha256sums=('938492a283c191bd2a81e0573a6d0a93f91477d37d9320f217ad63773fc81aab')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r246.ge5dcffd-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
