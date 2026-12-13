pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4936.g359bfb6
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4941.gc35886a-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4936.g359bfb6/opencode-rune-git-0.0.0.dev.r4941.gc35886a-1-x86_64.pkg.tar.zst")
sha256sums=('e77e5345527e261259dd78267cd910668a8362c48742170e90214d983e271d1d')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4941.gc35886a-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
