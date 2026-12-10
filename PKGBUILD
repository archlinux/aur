pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4227.g92d8248
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4227.g92d8248-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4227.g92d8248/opencode-rune-git-0.0.0.dev.r4227.g92d8248-1-x86_64.pkg.tar.zst")
sha256sums=('9034d8674b42938c4739536f5cc432edab4640a60cace04909a69741db30d88e')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4227.g92d8248-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
