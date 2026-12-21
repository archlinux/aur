pkgname=opencode-desktop-git-bin
pkgver=2.6.6.dev.r6546.gb018bfb
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.6.dev.r6546.gb018bfb-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.6.dev.r6546.gb018bfb/opencode-desktop-git-2.6.6.dev.r6546.gb018bfb-1-x86_64.pkg.tar.zst")
sha256sums=('1be6f3be0a225915d9c2b89c62234ddb97906dc00747c68fbc58fde632519db9')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.6.dev.r6546.gb018bfb-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
