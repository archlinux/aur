pkgname=opencode-desktop-git-bin
pkgver=2.6.3.dev.r5611.g256927a
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.3.dev.r5614.g854b948-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.3.dev.r5611.g256927a/opencode-desktop-git-2.6.3.dev.r5614.g854b948-1-x86_64.pkg.tar.zst")
sha256sums=('75292ffbb7ed2a66415108a1308c909c6d20f117791d480711430f79e0e527f2')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.3.dev.r5614.g854b948-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
