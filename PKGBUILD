pkgname=opencode-git-bin
pkgver=2.7.0.r97.g83534c7
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r97.g83534c7-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r97.g83534c7/opencode-git-2.7.0.r97.g83534c7-1-x86_64.pkg.tar.zst")
sha256sums=('3b70f025e1e61aeea693de0adabe6635dd4009abb2a107d2e2663fa1894fb2cb')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r97.g83534c7-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
