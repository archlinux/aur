pkgname=opencode-git-bin
pkgver=2.6.7.r304.ga995d50
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r304.ga995d50-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r304.ga995d50/opencode-git-2.6.7.r304.ga995d50-1-x86_64.pkg.tar.zst")
sha256sums=('c2048e275652738a11d84128539ce7aec444749c1f2c05f02745f10564ed3f86')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r304.ga995d50-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
