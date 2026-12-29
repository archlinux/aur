pkgname=opencode-git-bin
pkgver=2.6.7.r701.g307e375
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r701.g307e375-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r701.g307e375/opencode-git-2.6.7.r701.g307e375-1-x86_64.pkg.tar.zst")
sha256sums=('d77cea6bc2487db6c471addc7c91c7e3d4becf02d52207eff3fc2c721d42766b')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r701.g307e375-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
