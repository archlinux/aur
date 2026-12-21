pkgname=opencode-git-bin
pkgver=2.6.6.r583.g7405127
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r583.g7405127-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r583.g7405127/opencode-git-2.6.6.r583.g7405127-1-x86_64.pkg.tar.zst")
sha256sums=('71d640c34c8734753525d516ad733d05d840215864815f38ff136edade07052d')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r583.g7405127-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
