pkgname=opencode-git-bin
pkgver=2.7.0.r19.g6e1dd37
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r19.g6e1dd37-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r19.g6e1dd37/opencode-git-2.7.0.r19.g6e1dd37-1-x86_64.pkg.tar.zst")
sha256sums=('5a72b5e921de3fa1432920338b1786eeeb518f94fc65ec15aa0528c2e426564b')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r19.g6e1dd37-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
