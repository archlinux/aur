pkgname=opencode-git-bin
pkgver=2.7.0.r250.g1e61fb2
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r250.g1e61fb2-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r250.g1e61fb2/opencode-git-2.7.0.r250.g1e61fb2-1-x86_64.pkg.tar.zst")
sha256sums=('79c5068c7ae186e54e866ac8d129313b6eaed065f6cc6e5633987e648cd4a87e')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r250.g1e61fb2-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
