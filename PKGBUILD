pkgname=opencode-desktop-git-bin
pkgver=0.0.0.dev.r5063.g5b98f6f
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-0.0.0.dev.r5064.gb083f86-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-0.0.0.dev.r5063.g5b98f6f/opencode-desktop-git-0.0.0.dev.r5064.gb083f86-1-x86_64.pkg.tar.zst")
sha256sums=('a91f4e2483712ec253879f46d2e95066818472d109c008f74abe7b19e3060ddc')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-0.0.0.dev.r5064.gb083f86-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
