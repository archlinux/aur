pkgname=opencode-git-bin
pkgver=2.6.7.r629.g2e1502c
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r629.g2e1502c-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r629.g2e1502c/opencode-git-2.6.7.r629.g2e1502c-1-x86_64.pkg.tar.zst")
sha256sums=('0913d0f34038a69d9af39d20714652a0cdc38b42e2db15029508b94da6de2639')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r629.g2e1502c-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
