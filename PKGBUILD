pkgname=opencode-desktop-git-bin
pkgver=2.7.0.dev.r7148.g2c8ea04
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.7.0.dev.r7148.g2c8ea04-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.7.0.dev.r7148.g2c8ea04/opencode-desktop-git-2.7.0.dev.r7148.g2c8ea04-1-x86_64.pkg.tar.zst")
sha256sums=('17fbba5824214dd1f30c733cf75a2aa8a7244dfc2245cfe2a17ff0478dd23a49')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.7.0.dev.r7148.g2c8ea04-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
