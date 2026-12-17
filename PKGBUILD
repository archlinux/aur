pkgname=opencode-git-bin
pkgver=2.5.1.r5914.gb5d8c53
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5914.gb5d8c53-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5914.gb5d8c53/opencode-git-2.5.1.r5914.gb5d8c53-1-x86_64.pkg.tar.zst")
sha256sums=('d7fc2c14f3995d90d1ab9e4f1a233a4def138d4c9819ddf70f7b6f87f72648f1')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5914.gb5d8c53-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
