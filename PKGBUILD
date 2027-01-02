pkgname=opencode-git-bin
pkgver=2.7.0.r376.g64fec19
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r376.g64fec19-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r376.g64fec19/opencode-git-2.7.0.r376.g64fec19-1-x86_64.pkg.tar.zst")
sha256sums=('d72715cb2d74d7f99916d103be216e665b50b79ffeecaf0ba80961e72ec900b4')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r376.g64fec19-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
