pkgname=opencode-git-bin
pkgver=2.6.4.r449.g51ce9b6
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.4.r449.g51ce9b6-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.4.r449.g51ce9b6/opencode-git-2.6.4.r449.g51ce9b6-1-x86_64.pkg.tar.zst")
sha256sums=('9645b54e6df621eab49509085ccceca70ac3f43f3202388e3ae416578628d6aa')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.4.r449.g51ce9b6-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
