pkgname=opencode-git-bin
pkgver=2.6.7.r316.g84968ef
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r316.g84968ef-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r316.g84968ef/opencode-git-2.6.7.r316.g84968ef-1-x86_64.pkg.tar.zst")
sha256sums=('ec9c68b663c118096b77a9360a3642c40891e8d28fb625c18dcdc11e5c17776b')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r316.g84968ef-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
