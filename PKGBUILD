pkgname=opencode-git-bin
pkgver=2.6.6.r426.g8bfd863
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r426.g8bfd863-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r426.g8bfd863/opencode-git-2.6.6.r426.g8bfd863-1-x86_64.pkg.tar.zst")
sha256sums=('5f0033872723717a155378995d5e9cf0c0e3e36a7733147781196b57582270e2')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r426.g8bfd863-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
