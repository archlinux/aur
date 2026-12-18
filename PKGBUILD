pkgname=opencode-git-bin
pkgver=2.6.3.r218.gf1630e9
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.3.r218.gf1630e9-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.3.r218.gf1630e9/opencode-git-2.6.3.r218.gf1630e9-1-x86_64.pkg.tar.zst")
sha256sums=('c45151e7b75f89f4c3c19888d2582c47b3f6c0e7332b69b0b1abe9ece79f60ed')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.3.r218.gf1630e9-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
