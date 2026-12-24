pkgname=opencode-git-bin
pkgver=2.6.7.r350.gbc69180
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r350.gbc69180-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r350.gbc69180/opencode-git-2.6.7.r350.gbc69180-1-x86_64.pkg.tar.zst")
sha256sums=('efbaa33e5c58ae3cc655e943e0a1945b647466f20b9b1bc051337fb6314835d3')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r350.gbc69180-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
