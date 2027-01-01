pkgname=opencode-desktop-git-bin
pkgver=2.7.0.dev.r7221.g08f1ce4
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.7.0.dev.r7221.g08f1ce4-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.7.0.dev.r7221.g08f1ce4/opencode-desktop-git-2.7.0.dev.r7221.g08f1ce4-1-x86_64.pkg.tar.zst")
sha256sums=('3dfd8de16ce1cd3698beefdd603abbd19ee59cc9a94f4de638eb9998f0b01d69')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.7.0.dev.r7221.g08f1ce4-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
