pkgname=opencode-desktop-git-bin
pkgver=2.7.0.dev.r7212.g2eca235
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.7.0.dev.r7212.g2eca235-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.7.0.dev.r7212.g2eca235/opencode-desktop-git-2.7.0.dev.r7212.g2eca235-1-x86_64.pkg.tar.zst")
sha256sums=('d4bd6cbb0b84612f0e151c3868313cecdb35ff30fb1ae06eac0c98c835ee21c0')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.7.0.dev.r7212.g2eca235-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
