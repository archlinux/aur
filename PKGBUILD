pkgname=opencode-git-bin
pkgver=2.6.7.r331.ga71447e
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r331.ga71447e-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r331.ga71447e/opencode-git-2.6.7.r331.ga71447e-1-x86_64.pkg.tar.zst")
sha256sums=('5060f08ee9edc77d7f80cbf8cfca66e75a0707bbaef426b833084c9e736bda35')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r331.ga71447e-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
