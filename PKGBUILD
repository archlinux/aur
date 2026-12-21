pkgname=opencode-git-bin
pkgver=2.6.6.r342.g15c26f7
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r342.g15c26f7-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r342.g15c26f7/opencode-git-2.6.6.r342.g15c26f7-1-x86_64.pkg.tar.zst")
sha256sums=('849b116178b46806bce40bb9a5ad0392e3d816b146095253729962a8453abaed')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r342.g15c26f7-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
