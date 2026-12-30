pkgname=opencode-git-bin
pkgver=2.7.0.r79.gf097493
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r79.gf097493-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r79.gf097493/opencode-git-2.7.0.r79.gf097493-1-x86_64.pkg.tar.zst")
sha256sums=('710a20c63d9208c69a9393bab89c88ee0ebb500057a34723d729469a87a30c8c')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r79.gf097493-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
