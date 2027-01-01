pkgname=opencode-git-bin
pkgver=2.7.0.r267.g02fde3f
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r267.g02fde3f-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r267.g02fde3f/opencode-git-2.7.0.r267.g02fde3f-1-x86_64.pkg.tar.zst")
sha256sums=('04b56f2d75a28d83981df967815c956b739c890a1aca60692926f1e37bf5021a')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r267.g02fde3f-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
