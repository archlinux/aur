pkgname=opencode-desktop-git-bin
pkgver=2.6.6.dev.r6710.gb1845a8
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.6.dev.r6710.gb1845a8-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.6.dev.r6710.gb1845a8/opencode-desktop-git-2.6.6.dev.r6710.gb1845a8-1-x86_64.pkg.tar.zst")
sha256sums=('e1b09b4a8a116802a7bb755349c739f384457947e926026986ca7d274fc1a8ee')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.6.dev.r6710.gb1845a8-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
