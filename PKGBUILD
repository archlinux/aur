pkgname=opencode-git-bin
pkgver=2.6.6.r305.g5484155
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r305.g5484155-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r305.g5484155/opencode-git-2.6.6.r305.g5484155-1-x86_64.pkg.tar.zst")
sha256sums=('9d9d461dc595addaef48bf820c32f84d1892e5b9d8f1431e9095e47d50c538dd')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r305.g5484155-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
