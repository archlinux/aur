pkgname=opencode-git-bin
pkgver=2.6.4.r370.g656fb24
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.4.r370.g656fb24-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.4.r370.g656fb24/opencode-git-2.6.4.r370.g656fb24-1-x86_64.pkg.tar.zst")
sha256sums=('069234fe771229d035da018c45ac4660cc0625a00605fb202140be145f7fa6ee')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.4.r370.g656fb24-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
