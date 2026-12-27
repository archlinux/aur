pkgname=opencode-git-bin
pkgver=2.6.7.r556.ge14884b
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r556.ge14884b-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r556.ge14884b/opencode-git-2.6.7.r556.ge14884b-1-x86_64.pkg.tar.zst")
sha256sums=('314b3cf143fb82b5811c2387cfffe05ddce0c4c3ac3ca64a3ffa6f660edb1631')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r556.ge14884b-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
