pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r3806.g1749014
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r3806.g1749014-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r3806.g1749014/opencode-rune-git-0.0.0.dev.r3806.g1749014-1-x86_64.pkg.tar.zst")
sha256sums=('ec9b8e9979d33f978349f37943ccb2ce3b217139613757fdd55b22a93650f6a4')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r3806.g1749014-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
