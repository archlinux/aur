pkgname=opencode-git-bin
pkgver=2.6.7.r652.g4c70aec
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r652.g4c70aec-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r652.g4c70aec/opencode-git-2.6.7.r652.g4c70aec-1-x86_64.pkg.tar.zst")
sha256sums=('4aa6b8385fb922f548d273dc022e6571e07371f855016e37e16f447b1fa9d990')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r652.g4c70aec-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
