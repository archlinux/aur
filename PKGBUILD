pkgname=opencode-desktop-git-bin
pkgver=2.5.1.dev.r5167.gfedcbb9
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.5.1.dev.r5167.gfedcbb9-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.5.1.dev.r5167.gfedcbb9/opencode-desktop-git-2.5.1.dev.r5167.gfedcbb9-1-x86_64.pkg.tar.zst")
sha256sums=('1e433bd32c0fd8069af5f0075182ac9aa584e3002f24dd9824747ca2328c1f15')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.5.1.dev.r5167.gfedcbb9-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
