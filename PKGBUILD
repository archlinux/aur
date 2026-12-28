pkgname=opencode-desktop-git-bin
pkgver=2.6.7.dev.r7107.g54eb25c
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.7.dev.r7107.g54eb25c-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.7.dev.r7107.g54eb25c/opencode-desktop-git-2.6.7.dev.r7107.g54eb25c-1-x86_64.pkg.tar.zst")
sha256sums=('601eb579387cc90e9d9c94cb4693b1567f846af3b047d37d26d954cf7ceb8cc0')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.7.dev.r7107.g54eb25c-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
