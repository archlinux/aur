pkgname=opencode-git-bin
pkgver=2.5.1.r5627.g2183ebc
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5627.g2183ebc-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5627.g2183ebc/opencode-git-2.5.1.r5627.g2183ebc-1-x86_64.pkg.tar.zst")
sha256sums=('3a0a6813d9b99f98bad10af662b2524686172a2b4124a41ce13bd639f188e5a9')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5627.g2183ebc-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
