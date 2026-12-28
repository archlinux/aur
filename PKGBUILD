pkgname=opencode-git-bin
pkgver=2.6.7.r623.g9d17624
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r623.g9d17624-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r623.g9d17624/opencode-git-2.6.7.r623.g9d17624-1-x86_64.pkg.tar.zst")
sha256sums=('cfd8ba4ac38fab5eecdbdf1a06b74065e39c8a3f3f17575ef4e26dd9c6562161')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r623.g9d17624-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
