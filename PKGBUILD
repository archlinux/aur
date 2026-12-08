pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r3873.g99d297f
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r3873.g99d297f-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r3873.g99d297f/opencode-rune-git-0.0.0.dev.r3873.g99d297f-1-x86_64.pkg.tar.zst")
sha256sums=('cd8ef02d6dbc7a8d393c95fd1abe17a5e51bcf7ebd0436063b7d4186890f2a8d')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r3873.g99d297f-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
