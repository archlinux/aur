pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r3789.gf786929
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r3789.gf786929-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r3789.gf786929/opencode-rune-git-0.0.0.dev.r3789.gf786929-1-x86_64.pkg.tar.zst")
sha256sums=('eeea0cfef4f3ed724833870ce1df6f29fa950adef4e4266819a46b8d1fd8d2eb')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r3789.gf786929-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
