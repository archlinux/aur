pkgname=opencode-git-bin
pkgver=2.6.7.r311.g9ecb408
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r311.g9ecb408-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r311.g9ecb408/opencode-git-2.6.7.r311.g9ecb408-1-x86_64.pkg.tar.zst")
sha256sums=('42beb4288be3cba33e0de48fcbb389440a0b619c1355bb0af8f1ef2fed9d9e90')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r311.g9ecb408-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
