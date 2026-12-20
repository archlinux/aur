pkgname=opencode-desktop-git-bin
pkgver=2.6.6.dev.r6357.g4a96d14
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.6.dev.r6357.g4a96d14-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.6.dev.r6357.g4a96d14/opencode-desktop-git-2.6.6.dev.r6357.g4a96d14-1-x86_64.pkg.tar.zst")
sha256sums=('0bb86b0b77a41f17e61ea50ce157de7ebfb64d1b11abda26b85d7a607ff786d5')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.6.dev.r6357.g4a96d14-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
