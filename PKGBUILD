pkgname=opencode-git-bin
pkgver=2.6.6.r307.g03a30c3
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r307.g03a30c3-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r307.g03a30c3/opencode-git-2.6.6.r307.g03a30c3-1-x86_64.pkg.tar.zst")
sha256sums=('30665aa0eb6a1a15cb8a8e04d1b5b492dd3cf17e3d1e1d9df5492942e1aac9dd')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r307.g03a30c3-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
