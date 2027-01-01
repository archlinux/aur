pkgname=opencode-git-bin
pkgver=2.7.0.r278.g1a22971
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r278.g1a22971-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r278.g1a22971/opencode-git-2.7.0.r278.g1a22971-1-x86_64.pkg.tar.zst")
sha256sums=('91c303e924dc8ed3d4b20c1767b0817b19ed89c1c2f23c0eb8af5ece4c022f07')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r278.g1a22971-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
