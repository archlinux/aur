pkgname=opencode-git-bin
pkgver=2.5.1.r5438.g34a8275
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5438.g34a8275-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5438.g34a8275/opencode-git-2.5.1.r5438.g34a8275-1-x86_64.pkg.tar.zst")
sha256sums=('19e54b651bb4d8a91770c07963fdc5425f767e48535cea0b8d42a9b1c69822bb')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5438.g34a8275-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
