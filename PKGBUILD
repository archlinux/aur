pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4941.gc35886a
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4941.gc35886a-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4941.gc35886a/opencode-rune-git-0.0.0.dev.r4941.gc35886a-1-x86_64.pkg.tar.zst")
sha256sums=('f7e8914780eb7f39385281e3be9dc4b68bb1e732623eec2c81d93d5e19278a7a')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4941.gc35886a-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
