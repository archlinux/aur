pkgname=opencode-desktop-git-bin
pkgver=2.6.7.dev.r6908.g9367fff
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.7.dev.r6908.g9367fff-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.7.dev.r6908.g9367fff/opencode-desktop-git-2.6.7.dev.r6908.g9367fff-1-x86_64.pkg.tar.zst")
sha256sums=('2da4841f58bc66c84fc480fac60cf9dc072c1d22d4974ec51e9c847d84c14419')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.7.dev.r6908.g9367fff-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
