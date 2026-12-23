pkgname=opencode-git-bin
pkgver=2.6.7.r235.gfafe77b
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r235.gfafe77b-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r235.gfafe77b/opencode-git-2.6.7.r235.gfafe77b-1-x86_64.pkg.tar.zst")
sha256sums=('81858342f02290a1ec9fabde6a7a1711fff6ed2b7cbd0923f73446a88825f90a')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r235.gfafe77b-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
