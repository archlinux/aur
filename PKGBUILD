pkgname=opencode-git-bin
pkgver=2.6.4.r330.gd2fbcae
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.4.r330.gd2fbcae-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.4.r330.gd2fbcae/opencode-git-2.6.4.r330.gd2fbcae-1-x86_64.pkg.tar.zst")
sha256sums=('1c8b62ee00f8007050504078cd27c308bcaaa32633d9465025a27f76f5a69fe1')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.4.r330.gd2fbcae-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
