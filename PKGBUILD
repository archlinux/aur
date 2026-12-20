pkgname=opencode-git-bin
pkgver=2.6.6.r121.gfb32011
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r121.gfb32011-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r121.gfb32011/opencode-git-2.6.6.r121.gfb32011-1-x86_64.pkg.tar.zst")
sha256sums=('0735a16a686076446831472c4747e529a122f2cdbdcde0c20a7a0decc01a32a1')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r121.gfb32011-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
