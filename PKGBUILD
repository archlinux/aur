pkgname=opencode-git-bin
pkgver=2.7.0.r135.g489521e
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r135.g489521e-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r135.g489521e/opencode-git-2.7.0.r135.g489521e-1-x86_64.pkg.tar.zst")
sha256sums=('57d084b3578939ed85fb49bc659207dd165da5d6fcc14ee9f1f1fa387cdcf3bf')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r135.g489521e-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
