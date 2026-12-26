pkgname=opencode-git-bin
pkgver=2.6.7.r443.gc5db31e
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r443.gc5db31e-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r443.gc5db31e/opencode-git-2.6.7.r443.gc5db31e-1-x86_64.pkg.tar.zst")
sha256sums=('f5c10e3974fd784679f767d9e7e893dae6f3f91bbe0880afffad1b82adf0d43d')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r443.gc5db31e-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
