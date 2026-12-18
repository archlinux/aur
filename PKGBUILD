pkgname=opencode-desktop-git-bin
pkgver=2.6.3.dev.r5538.g02c5047
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.3.dev.r5557.g09d54c0-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.3.dev.r5538.g02c5047/opencode-desktop-git-2.6.3.dev.r5557.g09d54c0-1-x86_64.pkg.tar.zst")
sha256sums=('b7651b955881f1ce30ea01fb8c410d701cc30c6d677c9e8dfc2308327c897fa9')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.3.dev.r5557.g09d54c0-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
