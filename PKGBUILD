pkgname=opencode-git-bin
pkgver=2.6.6.r478.g76735da
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r478.g76735da-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r478.g76735da/opencode-git-2.6.6.r478.g76735da-1-x86_64.pkg.tar.zst")
sha256sums=('6709783ee043b01661c8b9d601cb4538aad5c1e2932cd79b0bc47e63b2a51ca8')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r478.g76735da-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
