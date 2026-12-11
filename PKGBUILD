pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4717.g3576f01
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4718.g103d2e5-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4717.g3576f01/opencode-rune-git-0.0.0.dev.r4718.g103d2e5-1-x86_64.pkg.tar.zst")
sha256sums=('c6546d04511add231ed475ff45e2882565e9d5f1a6c9f9be475e6ce50d6b88a0')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4718.g103d2e5-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
