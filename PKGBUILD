pkgname=opencode-git-bin
pkgver=2.6.4.r371.g446bde7
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.4.r371.g446bde7-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.4.r371.g446bde7/opencode-git-2.6.4.r371.g446bde7-1-x86_64.pkg.tar.zst")
sha256sums=('427682288a8f64e87d733fc389a219fe732dab1c6ce1477cd33fbbba9bf7536e')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.4.r371.g446bde7-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
