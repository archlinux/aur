pkgname=opencode-git-bin
pkgver=2.6.6.r314.ga9c4e4f
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r314.ga9c4e4f-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r314.ga9c4e4f/opencode-git-2.6.6.r314.ga9c4e4f-1-x86_64.pkg.tar.zst")
sha256sums=('407e9129f2637aa11ad4ffa01440bf2c76e0ff95c7fa449bd8a3f36d25f3b068')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r314.ga9c4e4f-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
