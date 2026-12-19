pkgname=opencode-desktop-git-bin
pkgver=2.6.4.dev.r5964.gea61326
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.4.dev.r5964.gea61326-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.4.dev.r5964.gea61326/opencode-desktop-git-2.6.4.dev.r5964.gea61326-1-x86_64.pkg.tar.zst")
sha256sums=('4e8da6cbfb91415e732a2e6a0464307a775e9c21dc2a67570d56ba7e88440ee7')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.4.dev.r5964.gea61326-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
