pkgname=opencode-desktop-git-bin
pkgver=2.7.0.dev.r7199.g7daf7e7
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.7.0.dev.r7199.g7daf7e7-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.7.0.dev.r7199.g7daf7e7/opencode-desktop-git-2.7.0.dev.r7199.g7daf7e7-1-x86_64.pkg.tar.zst")
sha256sums=('e36f0ca04b510cb0e4fd2e9ba4d82fbdda1881306cfde5a894c86a0df466a65f')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.7.0.dev.r7199.g7daf7e7-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
