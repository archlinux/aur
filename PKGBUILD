pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4665.gdd1313a
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4665.gdd1313a-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4665.gdd1313a/opencode-rune-git-0.0.0.dev.r4665.gdd1313a-1-x86_64.pkg.tar.zst")
sha256sums=('08a97419d09cc35af5415e298427a688929305775ace951f3b2c663c4fcbb497')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4665.gdd1313a-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
