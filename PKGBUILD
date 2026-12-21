pkgname=opencode-git-bin
pkgver=2.6.6.r319.g415d217
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r319.g415d217-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r319.g415d217/opencode-git-2.6.6.r319.g415d217-1-x86_64.pkg.tar.zst")
sha256sums=('7e346b4c05b332096ea67971d1c1ba62999df325f02f672fd482787cbd41b827')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r319.g415d217-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
