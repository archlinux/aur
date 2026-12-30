pkgname=opencode-git-bin
pkgver=2.7.0.r89.gc4c5d9b
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r89.gc4c5d9b-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r89.gc4c5d9b/opencode-git-2.7.0.r89.gc4c5d9b-1-x86_64.pkg.tar.zst")
sha256sums=('059f8f046eff214fcb566ac73d20baf2187073dff45adf539bc0cdca190d9a4f')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r89.gc4c5d9b-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
