pkgname=opencode-git-bin
pkgver=2.5.1.r5865.g8ce4920
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5865.g8ce4920-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5865.g8ce4920/opencode-git-2.5.1.r5865.g8ce4920-1-x86_64.pkg.tar.zst")
sha256sums=('08f3a8855c570e9d146d899a0a102ef41cd9d910e73912278f34377fe41bb4b1')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5865.g8ce4920-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
