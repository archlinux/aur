pkgname=opencode-git-bin
pkgver=2.5.1.r5858.g89188d7
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5858.g89188d7-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5858.g89188d7/opencode-git-2.5.1.r5858.g89188d7-1-x86_64.pkg.tar.zst")
sha256sums=('6debb132620747f36bcb798ca81b8805e4662a1513d5751b4c263f9f00315cd8')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5858.g89188d7-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
