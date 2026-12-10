pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4234.g091c421
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4236.g2c1290e-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4234.g091c421/opencode-rune-git-0.0.0.dev.r4236.g2c1290e-1-x86_64.pkg.tar.zst")
sha256sums=('7003cb6ad01b02788381ab536fc3e405a9d74f828f24e92a98b89b9d1627950b')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4236.g2c1290e-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
