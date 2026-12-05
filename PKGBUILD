pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r3730.g6a299e7
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r3730.g6a299e7-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r3730.g6a299e7/opencode-rune-git-0.0.0.dev.r3730.g6a299e7-1-x86_64.pkg.tar.zst")
sha256sums=('a760da6cd2958dc259b060df33a5a8add4d82c1cb15ddd915045d2a53000f511')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r3730.g6a299e7-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
