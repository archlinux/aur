pkgname=opencode-desktop-git-bin
pkgver=2.5.1.dev.r5169.g5cf1d4a
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.5.1.dev.r5169.g5cf1d4a-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.5.1.dev.r5169.g5cf1d4a/opencode-desktop-git-2.5.1.dev.r5169.g5cf1d4a-1-x86_64.pkg.tar.zst")
sha256sums=('a2d3e952b3dbf5a26a7dbf9fc95610cb8b10807bf271467d09b6110e727f951b')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.5.1.dev.r5169.g5cf1d4a-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
