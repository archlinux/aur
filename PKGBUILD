pkgname=opencode-git-bin
pkgver=2.6.1.r13.g0146167
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.1.r13.g0146167-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.1.r13.g0146167/opencode-git-2.6.1.r13.g0146167-1-x86_64.pkg.tar.zst")
sha256sums=('554531549912da4fb2720140fd3957fada90b2b6bf9a01a4d9870a0f8ab5758b')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.1.r13.g0146167-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
