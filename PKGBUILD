pkgname=opencode-git-bin
pkgver=2.5.1.r5631.gb391f0a
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5633.g8b8b8c8-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5631.gb391f0a/opencode-git-2.5.1.r5633.g8b8b8c8-1-x86_64.pkg.tar.zst")
sha256sums=('01921134642129007a4555291aa32df8eb62fe9c1d56f9473fa3cb99690c67b0')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5633.g8b8b8c8-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
