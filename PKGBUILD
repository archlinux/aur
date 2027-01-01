pkgname=opencode-git-bin
pkgver=2.7.0.r266.gad84315
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r266.gad84315-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r266.gad84315/opencode-git-2.7.0.r266.gad84315-1-x86_64.pkg.tar.zst")
sha256sums=('c90a2a5e0b0ca1f4aeb7b869dede7ed70ea4c1b8fb202c79a490958b0ea39c90')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r266.gad84315-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
