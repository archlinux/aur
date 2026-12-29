pkgname=opencode-git-bin
pkgver=2.6.7.r692.gdd14a17
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r692.gdd14a17-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r692.gdd14a17/opencode-git-2.6.7.r692.gdd14a17-1-x86_64.pkg.tar.zst")
sha256sums=('e836378e8e28163da0ec49ed28531c101f089ef2a47d3ccd7665ffb21fa9113a')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r692.gdd14a17-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
