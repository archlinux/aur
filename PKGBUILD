pkgname=opencode-git-bin
pkgver=2.5.1.r5845.g9c41660
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5845.g9c41660-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5845.g9c41660/opencode-git-2.5.1.r5845.g9c41660-1-x86_64.pkg.tar.zst")
sha256sums=('bdda0dca9c22ce65eb5bb9214185f0a1e77a4f14055e0f3eb44ea5dd8dfb3765')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5845.g9c41660-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
