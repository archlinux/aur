pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r3897.g8d4e6fb
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r3897.g8d4e6fb-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r3897.g8d4e6fb/opencode-rune-git-0.0.0.dev.r3897.g8d4e6fb-1-x86_64.pkg.tar.zst")
sha256sums=('d2740f09e030df5f01551dcf23084ec40a1a99d0b58986ed56f1ae02069a1a92')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r3897.g8d4e6fb-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
