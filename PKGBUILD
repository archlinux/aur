pkgname=opencode-git-bin
pkgver=2.5.1.r5643.g61190ec
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5643.g61190ec-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5643.g61190ec/opencode-git-2.5.1.r5643.g61190ec-1-x86_64.pkg.tar.zst")
sha256sums=('41b6c002db5d63feff250edb531a537ec2a18fde37efd872f8f6c965c4820136')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5643.g61190ec-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
