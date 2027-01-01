pkgname=opencode-git-bin
pkgver=2.7.0.r258.g2e80555
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r258.g2e80555-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r258.g2e80555/opencode-git-2.7.0.r258.g2e80555-1-x86_64.pkg.tar.zst")
sha256sums=('400c4cbfc538aaa52c8ca84d86b51fbe82f80179ea6213794fcc6686f5598f47')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r258.g2e80555-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
