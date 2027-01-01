pkgname=opencode-git-bin
pkgver=2.7.0.r269.g773da67
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r269.g773da67-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r269.g773da67/opencode-git-2.7.0.r269.g773da67-1-x86_64.pkg.tar.zst")
sha256sums=('ec2590d39cf734cd30a2ad9295efe3ffbe1da8f8c14d996cd573a75a7ef4c5b0')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r269.g773da67-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
