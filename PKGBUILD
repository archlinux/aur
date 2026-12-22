pkgname=opencode-git-bin
pkgver=2.6.7.r201.g7253f77
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r201.g7253f77-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r201.g7253f77/opencode-git-2.6.7.r201.g7253f77-1-x86_64.pkg.tar.zst")
sha256sums=('d45c3a8a25803e0f383ef0020d55526e503d1b97f986af6183f2990c9ee86895')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r201.g7253f77-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
