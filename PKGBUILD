pkgname=opencode-git-bin
pkgver=2.6.4.r427.g20461df
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.4.r427.g20461df-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.4.r427.g20461df/opencode-git-2.6.4.r427.g20461df-1-x86_64.pkg.tar.zst")
sha256sums=('835f3b833156f2eebb769225b49d0a9094e14e2233ba81555a69ce3a9b62cb98')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.4.r427.g20461df-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
