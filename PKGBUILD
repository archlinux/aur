pkgname=opencode-git-bin
pkgver=2.6.7.r649.g569c4e4
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r649.g569c4e4-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r649.g569c4e4/opencode-git-2.6.7.r649.g569c4e4-1-x86_64.pkg.tar.zst")
sha256sums=('1dd210369f272d7ad373446a49c4dfd57d95aa24b22339add7e2ef8373f6f7b1')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r649.g569c4e4-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
