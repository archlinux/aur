pkgname=opencode-git-bin
pkgver=2.6.6.r263.ge1004d4
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r263.ge1004d4-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r263.ge1004d4/opencode-git-2.6.6.r263.ge1004d4-1-x86_64.pkg.tar.zst")
sha256sums=('5c3e205736ba53c0362e25f95c5e233a786acaed38741a996c5ab22dcae94536')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r263.ge1004d4-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
