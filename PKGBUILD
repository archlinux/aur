pkgname=opencode-git-bin
pkgver=2.7.0.r273.g581e121
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r273.g581e121-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r273.g581e121/opencode-git-2.7.0.r273.g581e121-1-x86_64.pkg.tar.zst")
sha256sums=('43be3e2d4f1d2ce7c8b6f2fc32a646ae25d14e4d21cd9706d321248ae9d8a346')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r273.g581e121-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
