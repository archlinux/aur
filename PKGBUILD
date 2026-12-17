pkgname=opencode-desktop-git-bin
pkgver=2.5.1.dev.r5331.g7596767
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.5.1.dev.r5333.gda9b331-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.5.1.dev.r5331.g7596767/opencode-desktop-git-2.5.1.dev.r5333.gda9b331-1-x86_64.pkg.tar.zst")
sha256sums=('7f6c340bd77844533a074c5b0484809a8dc6d476986d3d407246b6bd8cb2e859')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.5.1.dev.r5333.gda9b331-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
