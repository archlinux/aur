pkgname=opencode-git-bin
pkgver=2.6.7.r361.g3ddd198
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r361.g3ddd198-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r361.g3ddd198/opencode-git-2.6.7.r361.g3ddd198-1-x86_64.pkg.tar.zst")
sha256sums=('da0f0110954db743c802f87260d9c0794c9e1548ffcf051128c9d2e51c03c2b0')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r361.g3ddd198-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
