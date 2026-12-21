pkgname=opencode-git-bin
pkgver=2.6.6.r270.gc7bf632
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r270.gc7bf632-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r270.gc7bf632/opencode-git-2.6.6.r270.gc7bf632-1-x86_64.pkg.tar.zst")
sha256sums=('206e473196a318961dddd6326c1a87f9b3b728b99eb0a5ab023bac80e993ef7f')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r270.gc7bf632-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
