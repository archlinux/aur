pkgname=opencode-git-bin
pkgver=2.6.4.r441.ge7032bd
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.4.r441.ge7032bd-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.4.r441.ge7032bd/opencode-git-2.6.4.r441.ge7032bd-1-x86_64.pkg.tar.zst")
sha256sums=('cac5807272bb72ac62a18c15c15803e5ce441821c0f79b7b20b40287827de893')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.4.r441.ge7032bd-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
