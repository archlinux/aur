pkgname=opencode-desktop-git-bin
pkgver=2.5.1.dev.r5190.gd57ce58
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.5.1.dev.r5190.gd57ce58-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.5.1.dev.r5190.gd57ce58/opencode-desktop-git-2.5.1.dev.r5190.gd57ce58-1-x86_64.pkg.tar.zst")
sha256sums=('88a0a7b4dabe4f3a8e0318787a75d0e165729fbe30706b0eeb33de8d9af21354')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.5.1.dev.r5190.gd57ce58-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
