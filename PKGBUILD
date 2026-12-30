pkgname=opencode-git-bin
pkgver=2.7.0.r131.g35d00b0
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r131.g35d00b0-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r131.g35d00b0/opencode-git-2.7.0.r131.g35d00b0-1-x86_64.pkg.tar.zst")
sha256sums=('1043db160a09849d4c468afacf46bff437b1ff5a8bd9f1b3331aca2bb9834f07')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r131.g35d00b0-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
