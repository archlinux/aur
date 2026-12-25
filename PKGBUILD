pkgname=opencode-git-bin
pkgver=2.6.7.r353.ga5b37ce
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r353.ga5b37ce-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r353.ga5b37ce/opencode-git-2.6.7.r353.ga5b37ce-1-x86_64.pkg.tar.zst")
sha256sums=('1463b0e8c7b2fd4ecceca7915140179aaa013a8ebcf5ccdff61b1ceb15660429')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r353.ga5b37ce-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
