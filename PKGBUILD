pkgname=opencode-git-bin
pkgver=2.6.7.r578.gd538749
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r578.gd538749-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r578.gd538749/opencode-git-2.6.7.r578.gd538749-1-x86_64.pkg.tar.zst")
sha256sums=('b7591c91bccf43903a7004d86745f9ae6ba407cfe3315a7e70d71d523288d242')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r578.gd538749-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
