pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r3802.g1bee3b1
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r3803.g044e470-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r3802.g1bee3b1/opencode-rune-git-0.0.0.dev.r3803.g044e470-1-x86_64.pkg.tar.zst")
sha256sums=('5ce9c5975650d515c1fdc3b1be3e7b3003a432c25772e95310b7b27ccc02e00e')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r3803.g044e470-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
