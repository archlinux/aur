pkgname=opencode-git-bin
pkgver=2.6.7.r397.g7a892a1
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r397.g7a892a1-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r397.g7a892a1/opencode-git-2.6.7.r397.g7a892a1-1-x86_64.pkg.tar.zst")
sha256sums=('907259a5e528e3f033389709963275dc9e7a51706a28ca166c17152878e01f6e')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r397.g7a892a1-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
