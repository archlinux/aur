pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r3994.gd0d6cd0
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r3995.gcba5006-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r3994.gd0d6cd0/opencode-rune-git-0.0.0.dev.r3995.gcba5006-1-x86_64.pkg.tar.zst")
sha256sums=('1ca9b2b1b4e029ce1dca1b15179a2626c354e4c8f13e126222867e749e95b43f')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r3995.gcba5006-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
