pkgname=opencode-git-bin
pkgver=2.6.7.r637.g7953b73
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r637.g7953b73-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r637.g7953b73/opencode-git-2.6.7.r637.g7953b73-1-x86_64.pkg.tar.zst")
sha256sums=('79eba623289a91a9d8197196f5ccc95270ae6beea734a4538fe4bbad5cfe37b1')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r637.g7953b73-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
