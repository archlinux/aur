pkgname=opencode-git-bin
pkgver=2.6.7.r581.g4c6a1d5
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r581.g4c6a1d5-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r581.g4c6a1d5/opencode-git-2.6.7.r581.g4c6a1d5-1-x86_64.pkg.tar.zst")
sha256sums=('c27e6effb8ea427f58414355df95dd8c05e51ebb8b50ef08ff5f6933980e9cf0')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r581.g4c6a1d5-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
