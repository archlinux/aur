pkgname=opencode-git-bin
pkgver=2.6.3.r255.g07d1853
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.3.r255.g07d1853-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.3.r255.g07d1853/opencode-git-2.6.3.r255.g07d1853-1-x86_64.pkg.tar.zst")
sha256sums=('cae4e9dfb1b2dd302d94c989dd3d4fd743227f91aede391a6195e146fd0cb53f')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.3.r255.g07d1853-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
