pkgname=opencode-desktop-git-bin
pkgver=0.0.0.dev.r5005.g056ed2c
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-0.0.0.dev.r5005.g056ed2c-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-0.0.0.dev.r5005.g056ed2c/opencode-desktop-git-0.0.0.dev.r5005.g056ed2c-1-x86_64.pkg.tar.zst")
sha256sums=('a9b50e69938b20581a3cdcc249357df84e73f78fa0dd1fda677396a5b9ff82ab')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-0.0.0.dev.r5005.g056ed2c-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
