pkgname=opencode-git-bin
pkgver=2.5.1.r5732.g146d0b6
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5732.g146d0b6-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5732.g146d0b6/opencode-git-2.5.1.r5732.g146d0b6-1-x86_64.pkg.tar.zst")
sha256sums=('bca0264c365fd5a8fdf2e862244d71824673e49096962639da4110d423e39149')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5732.g146d0b6-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
