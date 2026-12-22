pkgname=opencode-git-bin
pkgver=2.6.6.r612.g34074ec
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r612.g34074ec-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r612.g34074ec/opencode-git-2.6.6.r612.g34074ec-1-x86_64.pkg.tar.zst")
sha256sums=('5514acd63b5b32835ad4a3d9fd4ec394cf954a8dccf4cf203781dcba44d9a7eb')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r612.g34074ec-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
