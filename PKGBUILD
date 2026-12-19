pkgname=opencode-git-bin
pkgver=2.6.4.r393.g1c7bb7f
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.4.r393.g1c7bb7f-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.4.r393.g1c7bb7f/opencode-git-2.6.4.r393.g1c7bb7f-1-x86_64.pkg.tar.zst")
sha256sums=('7e6457f0b735880bacb89d630d6ef53314c14648f4cc0d11e52d32ec441a5425')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.4.r393.g1c7bb7f-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
