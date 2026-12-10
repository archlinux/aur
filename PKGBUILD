pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4473.g99c097c
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4474.g1c22829-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4473.g99c097c/opencode-rune-git-0.0.0.dev.r4474.g1c22829-1-x86_64.pkg.tar.zst")
sha256sums=('054e60415984898e76dc8330f0b684cc04c64f423c12c73843e05fb450704a3f')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4474.g1c22829-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
