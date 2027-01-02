pkgname=opencode-git-bin
pkgver=2.7.0.r355.ga8eb8e5
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r355.ga8eb8e5-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r355.ga8eb8e5/opencode-git-2.7.0.r355.ga8eb8e5-1-x86_64.pkg.tar.zst")
sha256sums=('e4885d058db66a82ad2ad868816c84bde4cd8d8c84a8e9bd5d3bb0f1d98feccb')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r355.ga8eb8e5-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
