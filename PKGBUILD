pkgname=opencode-git-bin
pkgver=2.6.0.r34.g853d4fe
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.0.r34.g853d4fe-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.0.r34.g853d4fe/opencode-git-2.6.0.r34.g853d4fe-1-x86_64.pkg.tar.zst")
sha256sums=('1a8054935a6e6ad2155053182bed74995dd8630de9f7d05c14b7658951aa4fde')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.0.r34.g853d4fe-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
