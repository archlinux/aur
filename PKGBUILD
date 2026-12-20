pkgname=opencode-git-bin
pkgver=2.6.5.r80.gf8bd370
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.5.r80.gf8bd370-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.5.r80.gf8bd370/opencode-git-2.6.5.r80.gf8bd370-1-x86_64.pkg.tar.zst")
sha256sums=('449890054d9d8ec8c7af8b35899d265ff41ce2f54b10c8849a7e17b7c676b957')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.5.r80.gf8bd370-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
