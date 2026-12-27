pkgname=opencode-git-bin
pkgver=2.6.7.r459.g3df3d3e
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r459.g3df3d3e-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r459.g3df3d3e/opencode-git-2.6.7.r459.g3df3d3e-1-x86_64.pkg.tar.zst")
sha256sums=('64e62abcc49ae96fa68e0b16a6ff36fa1cf2b36ecefcb9d88ffd24e697edd191')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r459.g3df3d3e-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
