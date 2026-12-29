pkgname=opencode-git-bin
pkgver=2.7.0.r53.g8e5aab4
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r53.g8e5aab4-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r53.g8e5aab4/opencode-git-2.7.0.r53.g8e5aab4-1-x86_64.pkg.tar.zst")
sha256sums=('f1f5ea82c30585960b6c434534f34ce701ace2e005f47cc58accb5973b7d6632')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r53.g8e5aab4-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
