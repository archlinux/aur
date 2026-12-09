pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r3972.geb29417
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r3972.geb29417-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r3972.geb29417/opencode-rune-git-0.0.0.dev.r3972.geb29417-1-x86_64.pkg.tar.zst")
sha256sums=('1ce1eba61652b3ce244d1fa803746f6883b24173f8e5e0e1dbf177cea7d9e2c4')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r3972.geb29417-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
