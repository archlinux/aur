pkgname=opencode-git-bin
pkgver=2.5.1.r5747.gaead65c
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5747.gaead65c-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5747.gaead65c/opencode-git-2.5.1.r5747.gaead65c-1-x86_64.pkg.tar.zst")
sha256sums=('fd8f4c9527e8a3ede14a9ab82fe04aac374ccf7b151d438e4bd9408f35f22289')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5747.gaead65c-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
