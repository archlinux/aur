pkgname=opencode-git-bin
pkgver=2.6.7.r626.ge840ee3
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r626.ge840ee3-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r626.ge840ee3/opencode-git-2.6.7.r626.ge840ee3-1-x86_64.pkg.tar.zst")
sha256sums=('46453b0844569e867dbf9a103acd6e72f35d0e1a4c86ac91f2b8d2a07c99701e')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r626.ge840ee3-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
