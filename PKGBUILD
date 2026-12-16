pkgname=opencode-git-bin
pkgver=2.5.1.r5901.g3b5fea5
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5901.g3b5fea5-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5901.g3b5fea5/opencode-git-2.5.1.r5901.g3b5fea5-1-x86_64.pkg.tar.zst")
sha256sums=('359bbaa9af7942f3f37eaef1827492fd538df9747b7a73b01f13e0dc711861f0')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5901.g3b5fea5-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
