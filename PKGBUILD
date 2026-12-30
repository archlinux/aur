pkgname=opencode-git-bin
pkgver=2.7.0.r77.gc672a63
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r77.gc672a63-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r77.gc672a63/opencode-git-2.7.0.r77.gc672a63-1-x86_64.pkg.tar.zst")
sha256sums=('3c61849addf918bb9e269cc6087089fef849e97300601a2406b54ccfbb85cfb1')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r77.gc672a63-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
