pkgname=opencode-git-bin
pkgver=2.7.0.r141.g33ecddc
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r141.g33ecddc-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r141.g33ecddc/opencode-git-2.7.0.r141.g33ecddc-1-x86_64.pkg.tar.zst")
sha256sums=('b6c1ad16506113f0374178f3cbeb38c719ba5c8916d8567626f53054cc3fd8eb')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r141.g33ecddc-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
