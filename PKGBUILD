pkgname=opencode-git-bin
pkgver=2.5.1.r5882.gfe04457
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5882.gfe04457-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5882.gfe04457/opencode-git-2.5.1.r5882.gfe04457-1-x86_64.pkg.tar.zst")
sha256sums=('e49671c195057981d69bfc4983812bfa78d59ad08683ce73675191ecd510ec3a')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5882.gfe04457-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
