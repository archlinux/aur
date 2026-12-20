pkgname=opencode-git-bin
pkgver=2.6.4.r448.g748a86c
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.4.r448.g748a86c-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.4.r448.g748a86c/opencode-git-2.6.4.r448.g748a86c-1-x86_64.pkg.tar.zst")
sha256sums=('78234b3b778a59b55bb628145228950dae9af2774e0b5e1cb6aee06829954730')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.4.r448.g748a86c-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
