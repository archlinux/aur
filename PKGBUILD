pkgname=opencode-desktop-git-bin
pkgver=2.5.1.dev.r5264.g9def4f9
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.5.1.dev.r5265.gf69a0d6-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.5.1.dev.r5264.g9def4f9/opencode-desktop-git-2.5.1.dev.r5265.gf69a0d6-1-x86_64.pkg.tar.zst")
sha256sums=('1562e3e0353d5d46e728247d8ae0dd853ca47e4015122f1e25ece0d17cb9fcaa')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.5.1.dev.r5265.gf69a0d6-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
