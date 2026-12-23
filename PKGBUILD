pkgname=opencode-git-bin
pkgver=2.6.7.r296.g8b40923
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r296.g8b40923-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r296.g8b40923/opencode-git-2.6.7.r296.g8b40923-1-x86_64.pkg.tar.zst")
sha256sums=('7c7f392d568f615eec2982b5fc61f2ccf599e7f02f5dfabcf554e17f078c0581')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r296.g8b40923-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
