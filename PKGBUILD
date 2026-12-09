pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4142.g6a743f4
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4142.g6a743f4-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4142.g6a743f4/opencode-rune-git-0.0.0.dev.r4142.g6a743f4-1-x86_64.pkg.tar.zst")
sha256sums=('e154cf914a285418c983d1551fa6e5963d17e0b99c80719acfc28c13bad9cb34')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4142.g6a743f4-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
