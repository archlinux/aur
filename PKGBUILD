pkgname=opencode-git-bin
pkgver=2.6.0.r35.g671a897
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.0.r36.g64f57c0-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.0.r35.g671a897/opencode-git-2.6.0.r36.g64f57c0-1-x86_64.pkg.tar.zst")
sha256sums=('761fee253d49d22fb7d704f0b60cc22cba45687ad8c01c6c191b5b0d5a5cf87b')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.0.r36.g64f57c0-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
