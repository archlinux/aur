pkgname=opencode-desktop-git-bin
pkgver=2.7.0.dev.r7160.g396f5496b
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.7.0.dev.r7160.g396f5496b-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.7.0.dev.r7160.g396f5496b/opencode-desktop-git-2.7.0.dev.r7160.g396f5496b-1-x86_64.pkg.tar.zst")
sha256sums=('d8eff1a97198f3fc16d1f91d73e15b0adc1863487c88c6678edcf27124033557')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.7.0.dev.r7160.g396f5496b-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
