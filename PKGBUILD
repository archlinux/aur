pkgname=opencode-desktop-git-bin
pkgver=2.6.7.dev.r7120.ge09c3df
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.7.dev.r7120.ge09c3df-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.7.dev.r7120.ge09c3df/opencode-desktop-git-2.6.7.dev.r7120.ge09c3df-1-x86_64.pkg.tar.zst")
sha256sums=('ddf2a8d097999887506a063238ab7a0b2f65107dba3f6d440f83c4fa30124a55')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.7.dev.r7120.ge09c3df-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
