pkgname=opencode-desktop-git-bin
pkgver=2.6.6.dev.r6721.g34074ec
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.6.dev.r6721.g34074ec-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.6.dev.r6721.g34074ec/opencode-desktop-git-2.6.6.dev.r6721.g34074ec-1-x86_64.pkg.tar.zst")
sha256sums=('0fb651fbe63776c1d0686f6b9edd456ec9c82f6efec0f56c04420349b4dc7dbe')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.6.dev.r6721.g34074ec-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
