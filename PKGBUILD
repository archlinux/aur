pkgname=opencode-git-bin
pkgver=2.6.7.r614.ga8fe768
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r614.ga8fe768-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r614.ga8fe768/opencode-git-2.6.7.r614.ga8fe768-1-x86_64.pkg.tar.zst")
sha256sums=('669d1894aa1954e722ed4d51260375f8d2fe4a297536d2f22bc60de2f4788ba6')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r614.ga8fe768-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
