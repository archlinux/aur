pkgname=opencode-git-bin
pkgver=2.5.1.r5601.gd967df8
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5601.gd967df8-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5601.gd967df8/opencode-git-2.5.1.r5601.gd967df8-1-x86_64.pkg.tar.zst")
sha256sums=('07068f4421271a56a426a4421c29aa60744295ab668ad5d6457df5066a1db998')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5601.gd967df8-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
