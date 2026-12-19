pkgname=opencode-desktop-git-bin
pkgver=2.6.4.dev.r5938.g0ec852c
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.4.dev.r5938.g0ec852c-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.4.dev.r5938.g0ec852c/opencode-desktop-git-2.6.4.dev.r5938.g0ec852c-1-x86_64.pkg.tar.zst")
sha256sums=('956ae33072545dc264e5e5f4682363122ba61c6585554febe16b016b56447979')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.4.dev.r5938.g0ec852c-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
