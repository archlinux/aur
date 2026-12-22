pkgname=opencode-git-bin
pkgver=2.6.6.r712.g2bf34b3
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r712.g2bf34b3-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r712.g2bf34b3/opencode-git-2.6.6.r712.g2bf34b3-1-x86_64.pkg.tar.zst")
sha256sums=('ba8477f879dec789d8c3df6d180835bc9660c2ca28292b9ce63cf9985a6a857d')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r712.g2bf34b3-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
