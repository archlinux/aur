pkgname=opencode-git-bin
pkgver=2.6.6.r295.g5628d4a
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r295.g5628d4a-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r295.g5628d4a/opencode-git-2.6.6.r295.g5628d4a-1-x86_64.pkg.tar.zst")
sha256sums=('145b171e0d5da9ae7674675ba1402e11f775a1f0401aecc835dd4eccce41a095')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r295.g5628d4a-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
