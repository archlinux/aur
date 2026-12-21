pkgname=opencode-git-bin
pkgver=2.6.6.r304.g8402538
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r304.g8402538-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r304.g8402538/opencode-git-2.6.6.r304.g8402538-1-x86_64.pkg.tar.zst")
sha256sums=('a4f5354017ea91aecf56ef7500157a8735873602302821b98a01ad13f1453f48')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r304.g8402538-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
