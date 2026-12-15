pkgname=opencode-git-bin
pkgver=2.5.1.r5592.gebbfe80
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5592.gebbfe80-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5592.gebbfe80/opencode-git-2.5.1.r5592.gebbfe80-1-x86_64.pkg.tar.zst")
sha256sums=('83f8ca1771601da2677b71de0c22e1c2f875f0ecdbcf98b92716b6e70298eedc')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5592.gebbfe80-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
