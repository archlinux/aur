pkgname=opencode-desktop-git-bin
pkgver=2.5.1.dev.r5373.g7df2954
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.5.1.dev.r5376.gfea9597-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.5.1.dev.r5373.g7df2954/opencode-desktop-git-2.5.1.dev.r5376.gfea9597-1-x86_64.pkg.tar.zst")
sha256sums=('22b3cb5f110e439ac1e5215c0e11d7c8c40a1cfc9ebc485dedf1b2015ed2a85f')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.5.1.dev.r5376.gfea9597-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
