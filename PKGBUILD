pkgname=opencode-git-bin
pkgver=2.6.6.r27.g1229622
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r27.g1229622-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r27.g1229622/opencode-git-2.6.6.r27.g1229622-1-x86_64.pkg.tar.zst")
sha256sums=('ed3c5b8b0a3f9186ff3df60d75fa2ce6cfa294ec2c4cde5c984ba18887c75870')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r27.g1229622-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
