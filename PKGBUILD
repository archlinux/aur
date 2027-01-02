pkgname=opencode-git-bin
pkgver=2.7.0.r335.gf269c08
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r335.gf269c08-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r335.gf269c08/opencode-git-2.7.0.r335.gf269c08-1-x86_64.pkg.tar.zst")
sha256sums=('1cd0d825bb9c54f1308ee4368382c1b8dedf35840ed585a1f0bd08d514e9cf28')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r335.gf269c08-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
