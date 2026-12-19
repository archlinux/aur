# Maintainer: araaha <ara.ahady@gmail.com>
pkgname=warpr-bin
pkgver=0.2.0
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
sha256sums_x86_64=('0d1bca9c3149d8bd5042b17012b7c52d0e6976d65cd8bc501ca85a8700c73d21')
sha256sums_aarch64=('f14836905db348d3158b4c4aca177975dc4001f8492f6e86049737d00e895508')

package() {
  cd "warpr-$pkgver-$CARCH-linux"
  install -Dm755 warpr -t "$pkgdir/usr/bin/"
  install -Dm644 completions/warpr.bash "$pkgdir/usr/share/bash-completion/completions/warpr"
  install -Dm644 completions/_warpr "$pkgdir/usr/share/zsh/site-functions/_warpr"
  install -Dm644 completions/warpr.fish "$pkgdir/usr/share/fish/vendor_completions.d/warpr.fish"
  install -Dm644 README.md config.example.toml -t "$pkgdir/usr/share/doc/warpr/"
}
