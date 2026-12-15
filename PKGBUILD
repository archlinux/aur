pkgname=opencode-git-bin
pkgver=2.5.1.r5759.gcc633e1
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5759.gcc633e1-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5759.gcc633e1/opencode-git-2.5.1.r5759.gcc633e1-1-x86_64.pkg.tar.zst")
sha256sums=('eeed98122b69e35998fbef4863e124f7dd76ad07378db2e074177553ff5284d9')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5759.gcc633e1-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
