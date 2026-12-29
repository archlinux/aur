pkgname=opencode-git-bin
pkgver=2.7.0.r24.g321578d
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r24.g321578d-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r24.g321578d/opencode-git-2.7.0.r24.g321578d-1-x86_64.pkg.tar.zst")
sha256sums=('a0706e1a515a38f99963af2e115198b7e289d88a7590abb4de67e81b5f923a6e')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r24.g321578d-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
