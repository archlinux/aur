pkgname=opencode-desktop-git-bin
pkgver=2.6.6.dev.r6212.g925b042
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.6.dev.r6212.g925b042-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.6.dev.r6212.g925b042/opencode-desktop-git-2.6.6.dev.r6212.g925b042-1-x86_64.pkg.tar.zst")
sha256sums=('f622364e4b61989d7785fe825d2553d6256a53e0132f38b097f3ef7febbb8bb1')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.6.dev.r6212.g925b042-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
