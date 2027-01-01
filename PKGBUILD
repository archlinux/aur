pkgname=opencode-git-bin
pkgver=2.7.0.r301.g46f7fb1
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r301.g46f7fb1-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r301.g46f7fb1/opencode-git-2.7.0.r301.g46f7fb1-1-x86_64.pkg.tar.zst")
sha256sums=('c75529c1e74365e03c5558f9ed8f4075eebdfe4c15d93fe5491d3456f641b1a2')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r301.g46f7fb1-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
