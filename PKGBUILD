pkgname=opencode-desktop-git-bin
pkgver=2.6.4.dev.r6097.g2c035fd
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.4.dev.r6097.g2c035fd-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.4.dev.r6097.g2c035fd/opencode-desktop-git-2.6.4.dev.r6097.g2c035fd-1-x86_64.pkg.tar.zst")
sha256sums=('5194a38d28790ae13d320f13f7adfdc41bdebf27834353413ca79d8eaa8c715a')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.4.dev.r6097.g2c035fd-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
