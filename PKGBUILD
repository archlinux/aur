pkgname=opencode-git-bin
pkgver=2.6.7.r394.g2b6fbdf
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r394.g2b6fbdf-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r394.g2b6fbdf/opencode-git-2.6.7.r394.g2b6fbdf-1-x86_64.pkg.tar.zst")
sha256sums=('ceab8aabcdb8c6c0427616585b81bed138df9951800bb215571d8551d66f5875')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r394.g2b6fbdf-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
