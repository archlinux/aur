pkgname=opencode-git-bin
pkgver=2.6.6.r84.g8fd88f1
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r84.g8fd88f1-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r84.g8fd88f1/opencode-git-2.6.6.r84.g8fd88f1-1-x86_64.pkg.tar.zst")
sha256sums=('d6d2310c3a85bcda851801951b758e790c7e4003f07ce856459e04185704c3e6')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r84.g8fd88f1-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
