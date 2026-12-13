pkgname=opencode-desktop-git-bin
pkgver=0.0.0.dev.r4975.g6300f67
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-0.0.0.dev.r4975.g6300f67-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-0.0.0.dev.r4975.g6300f67/opencode-desktop-git-0.0.0.dev.r4975.g6300f67-1-x86_64.pkg.tar.zst")
sha256sums=('002f2483b8c4872cdd9dd71b5168ca4cc96a05088af880572b03e63a179c56bd')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-0.0.0.dev.r4975.g6300f67-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
