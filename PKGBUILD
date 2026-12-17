pkgname=opencode-git-bin
pkgver=2.6.3.r39.g78b8464
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.3.r39.g78b8464-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.3.r39.g78b8464/opencode-git-2.6.3.r39.g78b8464-1-x86_64.pkg.tar.zst")
sha256sums=('aeb37c736eecbc32a03d0138b255f23eb45e9ed61d582e2dfae463ff55f144a9')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.3.r39.g78b8464-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
