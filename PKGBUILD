pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4796.g8672d76
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4796.g8672d76-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4796.g8672d76/opencode-rune-git-0.0.0.dev.r4796.g8672d76-1-x86_64.pkg.tar.zst")
sha256sums=('a2c21444081583e1b4e2a81f6bcb6126842820bef1440f6715f22ad6fafe8712')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4796.g8672d76-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
