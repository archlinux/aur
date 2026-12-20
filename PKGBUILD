pkgname=opencode-git-bin
pkgver=2.6.6.r181.g0015a3f
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r181.g0015a3f-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r181.g0015a3f/opencode-git-2.6.6.r181.g0015a3f-1-x86_64.pkg.tar.zst")
sha256sums=('3351476c9d35f4ebbb0a6549cf29e75ca891eae404e6bf0e885649f3ba1ba0c3')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r181.g0015a3f-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
