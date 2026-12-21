pkgname=opencode-git-bin
pkgver=2.6.6.r586.gf098926
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r586.gf098926-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r586.gf098926/opencode-git-2.6.6.r586.gf098926-1-x86_64.pkg.tar.zst")
sha256sums=('874924c2f0a556a20b291d6ede5943311656ad23854d00bab0dd2d80d8db62fa')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r586.gf098926-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
