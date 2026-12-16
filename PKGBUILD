pkgname=opencode-git-bin
pkgver=2.5.1.r5788.gcbec9e3
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5788.gcbec9e3-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5788.gcbec9e3/opencode-git-2.5.1.r5788.gcbec9e3-1-x86_64.pkg.tar.zst")
sha256sums=('3d19f9fe1b44fea58ee72cf6f64a9efcae9276a56243d9c726ddc940ce1c6c5d')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5788.gcbec9e3-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
