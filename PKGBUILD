pkgname=opencode-desktop-git-bin
pkgver=2.6.7.dev.r7010.ge60e25e
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.7.dev.r7010.ge60e25e-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.7.dev.r7010.ge60e25e/opencode-desktop-git-2.6.7.dev.r7010.ge60e25e-1-x86_64.pkg.tar.zst")
sha256sums=('bf3d2a2fd9f78224e94b005e8db644e867c4c7956595f2522fc44dbf193bdcc4')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.7.dev.r7010.ge60e25e-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
