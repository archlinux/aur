pkgname=opencode-git-bin
pkgver=2.6.1.r42.ge5d6b27
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.1.r42.ge5d6b27-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.1.r42.ge5d6b27/opencode-git-2.6.1.r42.ge5d6b27-1-x86_64.pkg.tar.zst")
sha256sums=('637aa5e79204af1adffac0fb7381d7f1c83e0babd52967956ab8ae30c46ddb60')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.1.r42.ge5d6b27-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
