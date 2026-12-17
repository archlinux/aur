pkgname=opencode-git-bin
pkgver=2.6.1.r45.ga5134b7
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.1.r45.ga5134b7-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.1.r45.ga5134b7/opencode-git-2.6.1.r45.ga5134b7-1-x86_64.pkg.tar.zst")
sha256sums=('f9a7f4efa06a31fdbb4b9ebbed5514801ff25039323962088ebdd5610f37dbee')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.1.r45.ga5134b7-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
