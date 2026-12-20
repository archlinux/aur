pkgname=opencode-git-bin
pkgver=2.6.6.r56.gc034042
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r56.gc034042-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r56.gc034042/opencode-git-2.6.6.r56.gc034042-1-x86_64.pkg.tar.zst")
sha256sums=('1a6502a92f02cc4fcbe0282945586667e86d514c41614b366726fcd809731da1')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r56.gc034042-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
