pkgname=opencode-git-bin
pkgver=2.6.7.r579.g730406d
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r579.g730406d-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r579.g730406d/opencode-git-2.6.7.r579.g730406d-1-x86_64.pkg.tar.zst")
sha256sums=('d91e52898edc5dd5816f7615bf6fc49fd646b7bfe6a3612f95e98859dab535bc')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r579.g730406d-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
