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
sha256sums=('0e9744edf496dbacbfba3f1081c7a63796a296a42a37b09d70a10bc8fab18664')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r363.g5e7e3c7-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
