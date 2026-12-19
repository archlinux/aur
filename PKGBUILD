pkgname=opencode-git-bin
pkgver=2.6.4.r281.gb873256
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.4.r281.gb873256-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.4.r281.gb873256/opencode-git-2.6.4.r281.gb873256-1-x86_64.pkg.tar.zst")
sha256sums=('c3faf34e2bf30ca4c733a89814cf96a17a2220ba21a9bd563d5c9f3008f3c796')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.4.r281.gb873256-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
