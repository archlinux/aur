pkgname=opencode-git-bin
pkgver=2.7.0.r275.gf55ebc3
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r275.gf55ebc3-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r275.gf55ebc3/opencode-git-2.7.0.r275.gf55ebc3-1-x86_64.pkg.tar.zst")
sha256sums=('2c4cb0df2f7c986919141c72b9db1bb75b5fe1e96e1670b80640c7fb73999893')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r275.gf55ebc3-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
