pkgname=opencode-git-bin
pkgver=2.6.7.r250.gec704bd
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r250.gec704bd-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r250.gec704bd/opencode-git-2.6.7.r250.gec704bd-1-x86_64.pkg.tar.zst")
sha256sums=('980f3580feae2828dfca375a73ad7cf7323851334b0ced158c8ce8ffb4650ba0')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r250.gec704bd-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
