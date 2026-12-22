pkgname=opencode-desktop-git-bin
pkgver=2.6.7.dev.r6994.g8e3d88a
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.7.dev.r6994.g8e3d88a-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.7.dev.r6994.g8e3d88a/opencode-desktop-git-2.6.7.dev.r6994.g8e3d88a-1-x86_64.pkg.tar.zst")
sha256sums=('e7b39241c8f8d57d33b1b631db6e94f712dbef012637f86a1e7307a89c12607c')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.7.dev.r6994.g8e3d88a-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
