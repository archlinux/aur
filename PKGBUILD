pkgname=opencode-git-bin
pkgver=2.7.0.r237.gf1d877b
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r237.gf1d877b-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r237.gf1d877b/opencode-git-2.7.0.r237.gf1d877b-1-x86_64.pkg.tar.zst")
sha256sums=('a43b031a79d9e1184170c835d4670b84ac734f4e9a6d9107ef0370cb2924b9c3')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r237.gf1d877b-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
