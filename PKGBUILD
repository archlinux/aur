pkgname=opencode-git-bin
pkgver=2.6.6.r460.gf2b3e0f
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r460.gf2b3e0f-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r460.gf2b3e0f/opencode-git-2.6.6.r460.gf2b3e0f-1-x86_64.pkg.tar.zst")
sha256sums=('c02d70e8ca437bc8ba5ecbc4e7946584e455f555bd2b23a1b462ec0abea0bfcf')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r460.gf2b3e0f-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
