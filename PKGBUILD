pkgname=opencode-git-bin
pkgver=2.5.1.r5700.gdc4ba42
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5700.gdc4ba42-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5700.gdc4ba42/opencode-git-2.5.1.r5700.gdc4ba42-1-x86_64.pkg.tar.zst")
sha256sums=('0d6cb5a0c284fdf20afbe8f5ffbf545285e9952abd02c5332c239f7a07f2fb53')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5700.gdc4ba42-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
