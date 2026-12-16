pkgname=opencode-desktop-git-bin
pkgver=2.5.1.dev.r5251.g563632e
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.5.1.dev.r5252.g35ef896-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.5.1.dev.r5251.g563632e/opencode-desktop-git-2.5.1.dev.r5252.g35ef896-1-x86_64.pkg.tar.zst")
sha256sums=('47196698fd14050986ba583b9c806d582cbd8cc6e227f921432480b8d3744419')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.5.1.dev.r5252.g35ef896-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
