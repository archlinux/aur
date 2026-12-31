pkgname=opencode-git-bin
pkgver=2.7.0.r234.g02aa145
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r234.g02aa145-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r234.g02aa145/opencode-git-2.7.0.r234.g02aa145-1-x86_64.pkg.tar.zst")
sha256sums=('299d30a5eed2abda9df8ea1be6208260695930217f45aad81f7db44e3c34fcd0')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r234.g02aa145-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
