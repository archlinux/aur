pkgname=opencode-git-bin
pkgver=2.6.6.r564.g4931ffe
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r564.g4931ffe-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r564.g4931ffe/opencode-git-2.6.6.r564.g4931ffe-1-x86_64.pkg.tar.zst")
sha256sums=('f600ef8f72da4b35edde5c98d67055f0d5e11a542e93156d45680641f33c9315')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r564.g4931ffe-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
