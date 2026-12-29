pkgname=opencode-desktop-git-bin
pkgver=2.7.0.dev.r7149.gc9304c4
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.7.0.dev.r7149.gc9304c4-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.7.0.dev.r7149.gc9304c4/opencode-desktop-git-2.7.0.dev.r7149.gc9304c4-1-x86_64.pkg.tar.zst")
sha256sums=('9d5e45b981f8671c2e31a0eda2f4d3a9c12959091b2b30f4d735b3b5cd66c9e7')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.7.0.dev.r7149.gc9304c4-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
