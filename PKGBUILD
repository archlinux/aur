pkgname=opencode-git-bin
pkgver=2.6.7.r205.g78ac48f
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r205.g78ac48f-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r205.g78ac48f/opencode-git-2.6.7.r205.g78ac48f-1-x86_64.pkg.tar.zst")
sha256sums=('ad2daa7258bd4c5c3c888620636e718ab260ac104114d0f9e23e5c88dba3c840')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r205.g78ac48f-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
