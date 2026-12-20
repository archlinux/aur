pkgname=opencode-desktop-git-bin
pkgver=2.6.6.dev.r6223.gb942028
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.6.dev.r6223.gb942028-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.6.dev.r6223.gb942028/opencode-desktop-git-2.6.6.dev.r6223.gb942028-1-x86_64.pkg.tar.zst")
sha256sums=('2748b5746ba265bdaf7a3d1d9d343421b19a8898e8fbda395bda00842d84f780')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.6.dev.r6223.gb942028-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
