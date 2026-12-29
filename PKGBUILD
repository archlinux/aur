pkgname=opencode-git-bin
pkgver=2.7.0.r31.g6501e2e
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r31.g6501e2e-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r31.g6501e2e/opencode-git-2.7.0.r31.g6501e2e-1-x86_64.pkg.tar.zst")
sha256sums=('6a241d82b6165a417b106aaf772d7fe384954c06cc4d56cc1387fc4c02ffaca9')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r31.g6501e2e-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
