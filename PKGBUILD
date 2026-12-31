pkgname=opencode-git-bin
pkgver=2.7.0.r213.g66853b8
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r213.g66853b8-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r213.g66853b8/opencode-git-2.7.0.r213.g66853b8-1-x86_64.pkg.tar.zst")
sha256sums=('a6c60fe7a32b4910ca1249bb98d4ee61fbdd5e6720ce3aacf9b2ea840c61ddae')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r213.g66853b8-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
