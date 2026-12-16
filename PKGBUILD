pkgname=opencode-git-bin
pkgver=2.5.1.r5777.gbd7edc7
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5777.gbd7edc7-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5777.gbd7edc7/opencode-git-2.5.1.r5777.gbd7edc7-1-x86_64.pkg.tar.zst")
sha256sums=('15c82552a2805f52cdb125049f50aa8668b1a907f88061952974c3fbf98db505')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5777.gbd7edc7-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
