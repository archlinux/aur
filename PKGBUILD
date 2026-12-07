pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r3850.gee512c7
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r3851.g6b3793e-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r3850.gee512c7/opencode-rune-git-0.0.0.dev.r3851.g6b3793e-1-x86_64.pkg.tar.zst")
sha256sums=('2a288e04b892e9a8a6f175404d2393a0be319212c3ff2fbf6c9dc8db1483fa2a')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r3851.g6b3793e-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
