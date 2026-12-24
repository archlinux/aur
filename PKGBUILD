pkgname=opencode-git-bin
pkgver=2.6.7.r347.g4aa3bcb
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r347.g4aa3bcb-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r347.g4aa3bcb/opencode-git-2.6.7.r347.g4aa3bcb-1-x86_64.pkg.tar.zst")
sha256sums=('6024de4d8f62c742147fb2f70894d84268789cc9833f2d3418d03be4acc7cb3a')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r347.g4aa3bcb-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
