pkgname=opencode-git-bin
pkgver=2.6.7.r576.g67c9ff8
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r576.g67c9ff8-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r576.g67c9ff8/opencode-git-2.6.7.r576.g67c9ff8-1-x86_64.pkg.tar.zst")
sha256sums=('72dc29bd3d2c0d6dec35d694fa871249f00e212b27ae0c4ccaefd64cb61a2615')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r576.g67c9ff8-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
