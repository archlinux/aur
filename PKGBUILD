pkgname=opencode-desktop-git-bin
pkgver=2.6.7.dev.r6912.gacb42d6
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.7.dev.r6912.gacb42d6-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.7.dev.r6912.gacb42d6/opencode-desktop-git-2.6.7.dev.r6912.gacb42d6-1-x86_64.pkg.tar.zst")
sha256sums=('dfd34056d8b0b8eb47ec16d04c0603548eee68e463fafa8dc00e447481ca11f1')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.7.dev.r6912.gacb42d6-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
