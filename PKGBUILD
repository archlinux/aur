pkgname=opencode-git-bin
pkgver=2.6.7.r321.g45787c0
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r321.g45787c0-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r321.g45787c0/opencode-git-2.6.7.r321.g45787c0-1-x86_64.pkg.tar.zst")
sha256sums=('1914d60530841c3f83a0126644601cb04f6e47f7fee4bbcbd454d606df087d8a')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r321.g45787c0-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
