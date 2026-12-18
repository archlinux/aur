pkgname=opencode-git-bin
pkgver=2.6.4.r161.g794cd99
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.4.r161.g794cd99-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.4.r161.g794cd99/opencode-git-2.6.4.r161.g794cd99-1-x86_64.pkg.tar.zst")
sha256sums=('c79874a4455d048462872dba86a1fc18c503eae3fe80356265d7ea8900fa92a1')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.4.r161.g794cd99-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
