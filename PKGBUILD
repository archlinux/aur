pkgname=opencode-git-bin
pkgver=2.6.7.r672.g5759b1a
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r672.g5759b1a-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r672.g5759b1a/opencode-git-2.6.7.r672.g5759b1a-1-x86_64.pkg.tar.zst")
sha256sums=('427623e09e486ebb6fc8103e5cdb32a3ca2ca68db775a3215078541e77daa462')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r672.g5759b1a-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
