pkgname=opencode-git-bin
pkgver=2.7.0.r78.g1bee8ef
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r78.g1bee8ef-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r78.g1bee8ef/opencode-git-2.7.0.r78.g1bee8ef-1-x86_64.pkg.tar.zst")
sha256sums=('5e2ec07ba51536b5bea378a7ec71d00cf3734dc8ba9be714eb28b918357290d1')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r78.g1bee8ef-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
