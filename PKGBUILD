pkgname=opencode-git-bin
pkgver=2.5.1.r5534.g2e3ad81
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5534.g2e3ad81-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5534.g2e3ad81/opencode-git-2.5.1.r5534.g2e3ad81-1-x86_64.pkg.tar.zst")
sha256sums=('1da56f32511717c04c2b68a71f8a6e7e3eae7c9282a247a91e2107cfb788a226')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5534.g2e3ad81-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
