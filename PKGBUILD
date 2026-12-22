pkgname=opencode-desktop-git-bin
pkgver=2.6.6.dev.r6766.g9715f79
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.6.dev.r6766.g9715f79-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.6.dev.r6766.g9715f79/opencode-desktop-git-2.6.6.dev.r6766.g9715f79-1-x86_64.pkg.tar.zst")
sha256sums=('b833dcde1a1e8befd9060b31124a29bf5e1e6ed15ff66eb549793ffcd5659b0b')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.6.dev.r6766.g9715f79-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
