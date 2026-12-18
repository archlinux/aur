# Maintainer: araaha <ara.ahady@gmail.com>
pkgname=warpr-bin
pkgver=0.1.0
pkgrel=1
pkgdesc='Keyboard pointer control for wlroots Wayland compositors, after warpd (prebuilt)'
arch=(x86_64 aarch64)
url='https://github.com/araaha/warpr'
license=(GPL-3.0-or-later)
depends=(gcc-libs glibc libxkbcommon)
optdepends=('grim: take the picture in screenshot mode'
            'libnotify: announce a screenshot')
provides=(warpr)
conflicts=(warpr)
source_x86_64=("$url/releases/download/v$pkgver/warpr-$pkgver-x86_64-linux.tar.gz")
source_aarch64=("$url/releases/download/v$pkgver/warpr-$pkgver-aarch64-linux.tar.gz")
sha256sums_x86_64=('3b5b7d3e16351857bf42014e3530907a6942421d32d36a2d5db4141fc44afc75')
sha256sums_aarch64=('ee393b951fd03be0a178d56f8b207f37c2fb8791166e55f5001b145fbbb0d710')

package() {
  cd "warpr-$pkgver-$CARCH-linux"
  install -Dm755 warpr -t "$pkgdir/usr/bin/"
  install -Dm644 completions/warpr.bash "$pkgdir/usr/share/bash-completion/completions/warpr"
  install -Dm644 completions/_warpr "$pkgdir/usr/share/zsh/site-functions/_warpr"
  install -Dm644 completions/warpr.fish "$pkgdir/usr/share/fish/vendor_completions.d/warpr.fish"
  install -Dm644 README.md config.example.toml -t "$pkgdir/usr/share/doc/warpr/"
}
