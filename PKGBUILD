pkgname=opencode-git-bin
pkgver=2.6.7.r663.g26d46df
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r663.g26d46df-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r663.g26d46df/opencode-git-2.6.7.r663.g26d46df-1-x86_64.pkg.tar.zst")
sha256sums=('db5a683590adfb6c540cfa38e6a3a9a6836501225b30742c05db5438ce29e20f')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r663.g26d46df-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
