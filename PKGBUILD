pkgname=opencode-git-bin
pkgver=2.6.7.r458.g6a0362f
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r458.g6a0362f-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r458.g6a0362f/opencode-git-2.6.7.r458.g6a0362f-1-x86_64.pkg.tar.zst")
sha256sums=('83e7b07ed9c6585190c07d9b9d0ca8fe0f41641b5b4c9a3bb0991aa9050a2e09')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r458.g6a0362f-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
