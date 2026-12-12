pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4786.g5fd1edb
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4786.g5fd1edb-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4786.g5fd1edb/opencode-rune-git-0.0.0.dev.r4786.g5fd1edb-1-x86_64.pkg.tar.zst")
sha256sums=('b719ca724e196f76909a971a0f4fc7f159fe9a6c56a4cccd54d49b4626b80097')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4786.g5fd1edb-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
