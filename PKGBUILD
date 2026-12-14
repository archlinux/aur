pkgname=opencode-git-bin
pkgver=2.5.1.r5572.g1ec2fce
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5572.g1ec2fce-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5572.g1ec2fce/opencode-git-2.5.1.r5572.g1ec2fce-1-x86_64.pkg.tar.zst")
sha256sums=('7adcdad26e0b42492f83b6e8cb0db1e789dd8f1e8f356611ca67ba89f68b400f')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5572.g1ec2fce-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
