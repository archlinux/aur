pkgname=opencode-git-bin
pkgver=2.6.5.r43.gc00caae
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.5.r43.gc00caae-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.5.r43.gc00caae/opencode-git-2.6.5.r43.gc00caae-1-x86_64.pkg.tar.zst")
sha256sums=('33670b8c2438707817c7b6641b161d63b97d37fe6c20f6262006f15ba891008b')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.5.r43.gc00caae-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
