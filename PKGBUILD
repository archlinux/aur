pkgname=opencode-git-bin
pkgver=2.7.0.r231.g1857b5b
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r231.g1857b5b-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r231.g1857b5b/opencode-git-2.7.0.r231.g1857b5b-1-x86_64.pkg.tar.zst")
sha256sums=('0f35aba4c99a1d1e53d1b0b7b0fea7bf407915c11b543ec3d3492ffb457f563b')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r231.g1857b5b-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
