pkgname=opencode-git-bin
pkgver=2.6.1.r32.gfa71dd7
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.1.r32.gfa71dd7-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.1.r32.gfa71dd7/opencode-git-2.6.1.r32.gfa71dd7-1-x86_64.pkg.tar.zst")
sha256sums=('ebd2715e58e356fe86578871d0f068cedb2998ee68fd42eed0296f379e7c241f')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.1.r32.gfa71dd7-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
