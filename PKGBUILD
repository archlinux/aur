pkgname=opencode-git-bin
pkgver=2.6.6.r165.g7a41444
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r165.g7a41444-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r165.g7a41444/opencode-git-2.6.6.r165.g7a41444-1-x86_64.pkg.tar.zst")
sha256sums=('aa7e6df48036ff5bac671c261512e8297d4e801c52a59e4729fd545dbb0e0ef7')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r165.g7a41444-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
