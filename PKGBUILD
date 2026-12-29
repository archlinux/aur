pkgname=opencode-desktop-git-bin
pkgver=2.7.0.dev.r7135.g60a9193
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.7.0.dev.r7135.g60a9193-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.7.0.dev.r7135.g60a9193/opencode-desktop-git-2.7.0.dev.r7135.g60a9193-1-x86_64.pkg.tar.zst")
sha256sums=('0d9fcc85dec10a9608bb417c221459d9bc83d023665ce1692d2bc313b5e4d2de')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.7.0.dev.r7135.g60a9193-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
