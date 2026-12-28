pkgname=opencode-git-bin
pkgver=2.6.7.r599.g9a16cb3
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r599.g9a16cb3-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r599.g9a16cb3/opencode-git-2.6.7.r599.g9a16cb3-1-x86_64.pkg.tar.zst")
sha256sums=('3ed50bf1fdbd8d4e14f30542d11b905f7557fb6e699cef9aa4ecf02af785d0f3')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r599.g9a16cb3-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
