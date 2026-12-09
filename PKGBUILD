pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4155.g8b63ddb
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4155.g8b63ddb-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4155.g8b63ddb/opencode-rune-git-0.0.0.dev.r4155.g8b63ddb-1-x86_64.pkg.tar.zst")
sha256sums=('a5210d738fc91ce62ae94f741fdbd0d0dc741e1a4698575cd7fd0c44d7977f79')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4155.g8b63ddb-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
