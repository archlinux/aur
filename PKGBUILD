pkgname=opencode-git-bin
pkgver=2.7.0.r64.gc40508d
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r64.gc40508d-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r64.gc40508d/opencode-git-2.7.0.r64.gc40508d-1-x86_64.pkg.tar.zst")
sha256sums=('49b7e5e4e3a8df4ef0845f6e1e25ec516837377118967f5492c579ee166f9c75')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r64.gc40508d-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
