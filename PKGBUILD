pkgname=opencode-git-bin
pkgver=2.6.7.r369.gd2d38ef
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r369.gd2d38ef-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r369.gd2d38ef/opencode-git-2.6.7.r369.gd2d38ef-1-x86_64.pkg.tar.zst")
sha256sums=('fee0dfd3c9365ab0365a8467de23f771fbc5094280ca66fbf8076e07608915a2')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r369.gd2d38ef-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
