pkgname=opencode-git-bin
pkgver=2.6.6.r133.g5d757fa
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r133.g5d757fa-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r133.g5d757fa/opencode-git-2.6.6.r133.g5d757fa-1-x86_64.pkg.tar.zst")
sha256sums=('801e370a9c18bfab579cebc6eb6ede962f3987a7ff6b35f0adfcb326bde66bf7')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r133.g5d757fa-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
