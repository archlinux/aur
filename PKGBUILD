pkgname=opencode-git-bin
pkgver=2.7.0.r56.g7c9f125
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r56.g7c9f125-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r56.g7c9f125/opencode-git-2.7.0.r56.g7c9f125-1-x86_64.pkg.tar.zst")
sha256sums=('ce36e3076c35885f942baa3147d7bf11b9d8d27a17bedeb4cf15b6b7489b4236')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r56.g7c9f125-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
