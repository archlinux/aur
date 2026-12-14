pkgname=opencode-git-bin
pkgver=2.5.1.r5551.g4b345b5
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5553.g8fcfd56-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5551.g4b345b5/opencode-git-2.5.1.r5553.g8fcfd56-1-x86_64.pkg.tar.zst")
sha256sums=('81d23c7a8775b49f7a2866d579cc67b293ad9082700ae21ccb33106a6a910295')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5553.g8fcfd56-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
