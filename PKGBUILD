pkgname=opencode-git-bin
pkgver=2.6.4.r401.g21e8f76
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.4.r401.g21e8f76-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.4.r401.g21e8f76/opencode-git-2.6.4.r401.g21e8f76-1-x86_64.pkg.tar.zst")
sha256sums=('b9e777d11f6734bea9eee54eff3006eee4cbe94f742f5baa8f39d9255a6e7675')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.4.r401.g21e8f76-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
