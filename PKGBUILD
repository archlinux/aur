pkgname=opencode-desktop-git-bin
pkgver=2.6.4.dev.r5910.gb2539bd
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.4.dev.r5910.gb2539bd-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.4.dev.r5910.gb2539bd/opencode-desktop-git-2.6.4.dev.r5910.gb2539bd-1-x86_64.pkg.tar.zst")
sha256sums=('ed61cf232549d313790abb61cece16a0c8d73412459e6fa7d0c6a8135013e1d0')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.4.dev.r5910.gb2539bd-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
