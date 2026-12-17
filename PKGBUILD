pkgname=opencode-desktop-git-bin
pkgver=2.5.1.dev.r5320.ge4b6d53
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.5.1.dev.r5321.gb5d8c53-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.5.1.dev.r5320.ge4b6d53/opencode-desktop-git-2.5.1.dev.r5321.gb5d8c53-1-x86_64.pkg.tar.zst")
sha256sums=('91d0fe5102cc4ff78a2c8206b2099d74b98dc3c73cc6085bd2397e7bfb81704f')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.5.1.dev.r5321.gb5d8c53-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
