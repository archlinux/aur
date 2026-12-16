pkgname=opencode-desktop-git-bin
pkgver=2.5.1.dev.r5204.gaf435e1
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.5.1.dev.r5205.g35db9eb-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.5.1.dev.r5204.gaf435e1/opencode-desktop-git-2.5.1.dev.r5205.g35db9eb-1-x86_64.pkg.tar.zst")
sha256sums=('ada14b3f1a2b9ca57419d4255fd7b9ec888cb949c8930c5a5822cbe6553a935d')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.5.1.dev.r5205.g35db9eb-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
