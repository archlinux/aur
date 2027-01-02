pkgname=opencode-git-bin
pkgver=2.7.0.r349.ga3597c4
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r349.ga3597c4-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r349.ga3597c4/opencode-git-2.7.0.r349.ga3597c4-1-x86_64.pkg.tar.zst")
sha256sums=('3dd1b51f046629c539401990d1b91232f1e66bca65f95c8744ccbb0cfbba5c67')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r349.ga3597c4-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
