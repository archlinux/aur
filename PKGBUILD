pkgname=opencode-desktop-git-bin
pkgver=2.5.1.dev.r5185.g87b7b9c
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.5.1.dev.r5190.gd57ce58-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.5.1.dev.r5185.g87b7b9c/opencode-desktop-git-2.5.1.dev.r5190.gd57ce58-1-x86_64.pkg.tar.zst")
sha256sums=('d5e5ae67e8caa42600a644eaf165765cedf3b87925290132b9641e558f58f279')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.5.1.dev.r5190.gd57ce58-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
