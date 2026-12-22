pkgname=opencode-git-bin
pkgver=2.6.6.r677.g24416c1
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r677.g24416c1-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r677.g24416c1/opencode-git-2.6.6.r677.g24416c1-1-x86_64.pkg.tar.zst")
sha256sums=('703470c24e43117d587f98393ed0fb96c64a1237a54b8fef3f16a7b91d5c31bf')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r677.g24416c1-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
