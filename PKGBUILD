pkgname=opencode-desktop-git-bin
pkgver=2.7.0.dev.r7245.g9cd1d9e
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.7.0.dev.r7245.g9cd1d9e-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.7.0.dev.r7245.g9cd1d9e/opencode-desktop-git-2.7.0.dev.r7245.g9cd1d9e-1-x86_64.pkg.tar.zst")
sha256sums=('b0e9c0e30512d6f00b336d3b91649a1d62928e91ddd760215c6a974ca31a40de')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.7.0.dev.r7245.g9cd1d9e-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
