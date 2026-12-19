pkgname=opencode-git-bin
pkgver=2.6.4.r384.gb7600c4
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.4.r384.gb7600c4-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.4.r384.gb7600c4/opencode-git-2.6.4.r384.gb7600c4-1-x86_64.pkg.tar.zst")
sha256sums=('f7c808b13035d9fc8bf0d9ce29ed9a011f05e4bd048df6f97b1f50c6c1fb4ef5')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.4.r384.gb7600c4-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
