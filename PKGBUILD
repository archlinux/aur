pkgname=opencode-git-bin
pkgver=2.6.7.r225.g477babb
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r225.g477babb-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r225.g477babb/opencode-git-2.6.7.r225.g477babb-1-x86_64.pkg.tar.zst")
sha256sums=('d0a3ee3814fb5d5a8301b0f6eae494cd182398ebed4a23eb7a069ec3a9e402b2')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r225.g477babb-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
