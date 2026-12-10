pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4526.g50314ce
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4527.g7539ed0-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4526.g50314ce/opencode-rune-git-0.0.0.dev.r4527.g7539ed0-1-x86_64.pkg.tar.zst")
sha256sums=('a0d54e512743f53304e0920f612dbf9e136a735e63d8fcf91ef2bc790c3e827f')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4527.g7539ed0-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
