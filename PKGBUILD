pkgname=opencode-git-bin
pkgver=2.6.6.r561.g0eefdb9
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r561.g0eefdb9-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r561.g0eefdb9/opencode-git-2.6.6.r561.g0eefdb9-1-x86_64.pkg.tar.zst")
sha256sums=('d24d33239fe0a09d81d406f65ba1e55bb335333726b1fe7c4307bdc7ae0994e5')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r561.g0eefdb9-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
