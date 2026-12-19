pkgname=opencode-git-bin
pkgver=2.6.4.r369.gf3d6a12
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.4.r369.gf3d6a12-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.4.r369.gf3d6a12/opencode-git-2.6.4.r369.gf3d6a12-1-x86_64.pkg.tar.zst")
sha256sums=('7c1b025edcea41da017af59d6e750c76e32b910aba9981ff8b9d51e3e14bb343')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.4.r369.gf3d6a12-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
