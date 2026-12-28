pkgname=opencode-git-bin
pkgver=2.6.7.r602.g67061cb
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r602.g67061cb-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r602.g67061cb/opencode-git-2.6.7.r602.g67061cb-1-x86_64.pkg.tar.zst")
sha256sums=('1a3a853684ccbadef05b8e4bc7b80473aecfde8d408c3a519ca172169ffc1013')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r602.g67061cb-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
