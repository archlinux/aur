pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4857.g3fe54ae
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4858.gebfa203-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4857.g3fe54ae/opencode-rune-git-0.0.0.dev.r4858.gebfa203-1-x86_64.pkg.tar.zst")
sha256sums=('b2f1ee51de36a34ff3246086f7975d673465fd314fa32e1e2c397fb3cc18ad9f')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4858.gebfa203-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
