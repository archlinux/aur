pkgname=opencode-git-bin
pkgver=2.5.1.r5925.g7596767
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5925.g7596767-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5925.g7596767/opencode-git-2.5.1.r5925.g7596767-1-x86_64.pkg.tar.zst")
sha256sums=('c64124be7a3413adbac1842f5fc168014908df7640878733bddcdd77eef07b0c')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5925.g7596767-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
