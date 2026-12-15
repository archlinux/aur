pkgname=opencode-git-bin
pkgver=2.5.1.r5692.g546a149
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5692.g546a149-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5692.g546a149/opencode-git-2.5.1.r5692.g546a149-1-x86_64.pkg.tar.zst")
sha256sums=('b587905904b5c0ad29f6769b257e19dd5df2418b252cb95f67d7c8d499657680')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5692.g546a149-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
