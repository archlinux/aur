pkgname=opencode-git-bin
pkgver=2.6.6.r308.g126d4f8
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r308.g126d4f8-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r308.g126d4f8/opencode-git-2.6.6.r308.g126d4f8-1-x86_64.pkg.tar.zst")
sha256sums=('919c85c13ff6715dfc3080f46d277b1e03f76a6f975edc9dfb072246c0c60815')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r308.g126d4f8-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
