pkgname=opencode-git-bin
pkgver=2.5.1.r5628.g4398592
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5628.g4398592-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5628.g4398592/opencode-git-2.5.1.r5628.g4398592-1-x86_64.pkg.tar.zst")
sha256sums=('9ac1f9f43b0903b520ca0c430de43dc893d6a2fae6e5fb3d44fc7b37c6a31016')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5628.g4398592-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
