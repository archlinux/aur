pkgname=opencode-git-bin
pkgver=2.6.6.r251.gc5c5665
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r251.gc5c5665-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r251.gc5c5665/opencode-git-2.6.6.r251.gc5c5665-1-x86_64.pkg.tar.zst")
sha256sums=('8b0d9ab910f78a362bd609f84b6421a92dc32956a4eccf2194ae5827a9ad0bae')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r251.gc5c5665-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
