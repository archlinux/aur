pkgname=opencode-git-bin
pkgver=2.5.1.r5447.g9b713c9
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5447.g9b713c9-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5447.g9b713c9/opencode-git-2.5.1.r5447.g9b713c9-1-x86_64.pkg.tar.zst")
sha256sums=('fa2d21d03a062d9ececac9ba314be359552a2e6feb83d405e10af6be7e9839f5')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5447.g9b713c9-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
