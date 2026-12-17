pkgname=opencode-desktop-git-bin
pkgver=2.6.1.dev.r5434.g81e0162
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.1.dev.r5434.g81e0162-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.1.dev.r5434.g81e0162/opencode-desktop-git-2.6.1.dev.r5434.g81e0162-1-x86_64.pkg.tar.zst")
sha256sums=('af4d755d549f97afdb69ebe09e73ce4e2ddf61282bf9ba418f1052d35687eda0')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.1.dev.r5434.g81e0162-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
