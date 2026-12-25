pkgname=opencode-git-bin
pkgver=2.6.7.r363.g5e7e3c7
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r363.g5e7e3c7-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r363.g5e7e3c7/opencode-git-2.6.7.r363.g5e7e3c7-1-x86_64.pkg.tar.zst")
sha256sums=('c000057b34a07263a899cca690f4f5cc1a0e31a35fa0061ad7a456f7c710a073')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r363.g5e7e3c7-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
