pkgname=opencode-git-bin
pkgver=2.7.0.r66.g396f5496b
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r66.g396f5496b-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r66.g396f5496b/opencode-git-2.7.0.r66.g396f5496b-1-x86_64.pkg.tar.zst")
sha256sums=('049571ee1ecf887b787e57bac34177ff67f803de84b0baa26d32453a532de18d')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r66.g396f5496b-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
