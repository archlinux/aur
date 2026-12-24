pkgname=opencode-desktop-git-bin
pkgver=2.6.7.dev.r7007.g84968ef
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.7.dev.r7007.g84968ef-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.7.dev.r7007.g84968ef/opencode-desktop-git-2.6.7.dev.r7007.g84968ef-1-x86_64.pkg.tar.zst")
sha256sums=('e0cd4f0234aa2e48e4f2befacb3c5e57496b64f127cc7bd9e5d437c301b85bef')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.7.dev.r7007.g84968ef-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
