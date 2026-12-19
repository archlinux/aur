pkgname=opencode-desktop-git-bin
pkgver=2.6.4.dev.r6065.g22c4dcc
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.4.dev.r6065.g22c4dcc-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.4.dev.r6065.g22c4dcc/opencode-desktop-git-2.6.4.dev.r6065.g22c4dcc-1-x86_64.pkg.tar.zst")
sha256sums=('2e2001b7f2ca0f2c325e862d5c6d405f82c910e5b9b0dcefecc9549748e0ccb9')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.4.dev.r6065.g22c4dcc-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
