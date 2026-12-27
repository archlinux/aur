pkgname=opencode-git-bin
pkgver=2.6.7.r541.gaee165b
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r541.gaee165b-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r541.gaee165b/opencode-git-2.6.7.r541.gaee165b-1-x86_64.pkg.tar.zst")
sha256sums=('715f99fbf3d4fa1be336077e27a8ca6cd0661718ab75a4f1404cf65c2e3d1df6')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r541.gaee165b-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
