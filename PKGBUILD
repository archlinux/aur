pkgname=opencode-git-bin
pkgver=2.6.7.r498.gf843ad6
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r498.gf843ad6-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r498.gf843ad6/opencode-git-2.6.7.r498.gf843ad6-1-x86_64.pkg.tar.zst")
sha256sums=('a4865400d7768bc163a18c372cfae0607f380cb62b171eb16c5a9463f78b63c4')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r498.gf843ad6-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
