pkgname=opencode-desktop-git-bin
pkgver=2.6.5.dev.r6165.gb22290e
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.5.dev.r6165.gb22290e-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.5.dev.r6165.gb22290e/opencode-desktop-git-2.6.5.dev.r6165.gb22290e-1-x86_64.pkg.tar.zst")
sha256sums=('78f4a8860b94d331049d5cd6abd1599a8e17314c2e2bc74e012b3b532b21656a')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.5.dev.r6165.gb22290e-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
