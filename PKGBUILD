pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4196.gb618b89
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4196.gb618b89-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4196.gb618b89/opencode-rune-git-0.0.0.dev.r4196.gb618b89-1-x86_64.pkg.tar.zst")
sha256sums=('dcf64d76858edc790e2d2b8dd7d9ab9676170bce5a26924e47754c154d99ad44')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4196.gb618b89-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
