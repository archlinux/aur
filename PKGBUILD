pkgname=opencode-git-bin
pkgver=2.7.0.r177.ge0738d7
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r177.ge0738d7-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r177.ge0738d7/opencode-git-2.7.0.r177.ge0738d7-1-x86_64.pkg.tar.zst")
sha256sums=('2a3b82ad972f8351c07777422c25c90d4e87c82ef70893dd78962db8cd4f5ee7')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r177.ge0738d7-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
