pkgname=opencode-git-bin
pkgver=2.5.1.r5475.g6eb263b
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5475.g6eb263b-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5475.g6eb263b/opencode-git-2.5.1.r5475.g6eb263b-1-x86_64.pkg.tar.zst")
sha256sums=('f678f4331b352a913d54d3a3c7bb523961120dfdaaae3346bf5d821859985e7c')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5475.g6eb263b-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
