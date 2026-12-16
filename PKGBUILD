pkgname=opencode-git-bin
pkgver=2.5.1.r5883.g4e536d5
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5883.g4e536d5-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5883.g4e536d5/opencode-git-2.5.1.r5883.g4e536d5-1-x86_64.pkg.tar.zst")
sha256sums=('d08f0925415735462729a8d998c2ae540f4c7bb0399c0ce5c04d0e46fe7eb42d')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5883.g4e536d5-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
