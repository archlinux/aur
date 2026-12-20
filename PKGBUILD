pkgname=opencode-git-bin
pkgver=2.6.6.r219.g5806817
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r219.g5806817-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r219.g5806817/opencode-git-2.6.6.r219.g5806817-1-x86_64.pkg.tar.zst")
sha256sums=('61b44bb04f1e1779928efab311e01b34fc2e8c739a5a0bffe5e706f56f35310d')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r219.g5806817-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
