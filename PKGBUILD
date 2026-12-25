pkgname=opencode-git-bin
pkgver=2.6.7.r382.gf584333
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r382.gf584333-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r382.gf584333/opencode-git-2.6.7.r382.gf584333-1-x86_64.pkg.tar.zst")
sha256sums=('aa283529b99064d7ee4e70f2a4592d3e895ba3c8ededf0e2512a798aa3a547f6')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r382.gf584333-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
