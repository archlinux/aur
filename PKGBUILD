pkgname=opencode-git-bin
pkgver=2.6.4.r450.g1eaee95
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.4.r450.g1eaee95-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.4.r450.g1eaee95/opencode-git-2.6.4.r450.g1eaee95-1-x86_64.pkg.tar.zst")
sha256sums=('10b88efc418866f81521329ee3898dd6d788d249c1c3c2547cb54f4cce90a288')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.4.r450.g1eaee95-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
