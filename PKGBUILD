pkgname=opencode-git-bin
pkgver=2.6.4.r356.gae302a0
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.4.r356.gae302a0-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.4.r356.gae302a0/opencode-git-2.6.4.r356.gae302a0-1-x86_64.pkg.tar.zst")
sha256sums=('8a023a03acfe187866ffd93138655de919512bdf46d45b4adf50f0d661929092')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.4.r356.gae302a0-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
