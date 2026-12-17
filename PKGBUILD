pkgname=opencode-desktop-git-bin
pkgver=2.5.1.dev.r5355.g611984b
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.5.1.dev.r5358.ga85cfc8-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.5.1.dev.r5355.g611984b/opencode-desktop-git-2.5.1.dev.r5358.ga85cfc8-1-x86_64.pkg.tar.zst")
sha256sums=('dda23452e5439ed1e5e413f21d102cdf5aa11d302e9baddfea762d1c4f08b281')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.5.1.dev.r5358.ga85cfc8-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
