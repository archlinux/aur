pkgname=opencode-git-bin
pkgver=2.6.7.r230.gfc932c8
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r230.gfc932c8-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r230.gfc932c8/opencode-git-2.6.7.r230.gfc932c8-1-x86_64.pkg.tar.zst")
sha256sums=('8245c868db675ba1118c02aa7bc3abe481e093a729c133778e4c5d4218254258')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r230.gfc932c8-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
