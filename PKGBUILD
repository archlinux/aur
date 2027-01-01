pkgname=opencode-desktop-git-bin
pkgver=2.7.0.dev.r7215.gfd15be1
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.7.0.dev.r7215.gfd15be1-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.7.0.dev.r7215.gfd15be1/opencode-desktop-git-2.7.0.dev.r7215.gfd15be1-1-x86_64.pkg.tar.zst")
sha256sums=('abc1ba3d35d354700f40219e49766593d74b69f5770d2a8f2fa2884bf91505e9')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.7.0.dev.r7215.gfd15be1-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
