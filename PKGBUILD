pkgname=opencode-git-bin
pkgver=2.7.0.r82.g8fac832
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r82.g8fac832-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r82.g8fac832/opencode-git-2.7.0.r82.g8fac832-1-x86_64.pkg.tar.zst")
sha256sums=('b556bf5660a2cc4bd78ba974e719e5fe13e7315a3ed6e3ecc612c1e73750fcea')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r82.g8fac832-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
