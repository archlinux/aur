pkgname=opencode-git-bin
pkgver=2.6.6.r302.gb7df667
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r302.gb7df667-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r302.gb7df667/opencode-git-2.6.6.r302.gb7df667-1-x86_64.pkg.tar.zst")
sha256sums=('c3f878a873fad2aee98e4f67ea124d4d67b3f5aafff214d54fb056afb8394d9e')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r302.gb7df667-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
