pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4933.gd11933c
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4935.g5e4e29e-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4933.gd11933c/opencode-rune-git-0.0.0.dev.r4935.g5e4e29e-1-x86_64.pkg.tar.zst")
sha256sums=('d6a08d9e1241c89fc559419845adfc117d2acb1998ca1c1984f3e95f9bfeeafa')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4935.g5e4e29e-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
