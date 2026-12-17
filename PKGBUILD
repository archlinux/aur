pkgname=opencode-git-bin
pkgver=2.6.1.r44.g61ec90d
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.1.r44.g61ec90d-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.1.r44.g61ec90d/opencode-git-2.6.1.r44.g61ec90d-1-x86_64.pkg.tar.zst")
sha256sums=('408908c2036ad1c9e95eaddcace5376047683263dc21ef59eda1d4f53595ffef')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.1.r44.g61ec90d-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
