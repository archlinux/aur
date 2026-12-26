# Maintainer: araaha <ara.ahady@gmail.com>
pkgname=warpr-bin
pkgver=0.3.1
pkgrel=1
pkgdesc='Keyboard pointer control for wlroots Wayland compositors, after warpd (prebuilt)'
arch=(x86_64 aarch64)
url='https://github.com/araaha/warpr'
license=(GPL-3.0-or-later)
depends=(gcc-libs glibc libxkbcommon)
optdepends=('wl-clipboard: copy a picked colour'
            'libnotify: announce a screenshot or a picked colour')
provides=(warpr)
conflicts=(warpr)
source_x86_64=("$url/releases/download/v$pkgver/warpr-$pkgver-x86_64-linux.tar.gz")
source_aarch64=("$url/releases/download/v$pkgver/warpr-$pkgver-aarch64-linux.tar.gz")
sha256sums_x86_64=('679e18ce8f06cb630d29e8f72e40c5686f1b396e113f617d129e0b209c9998bc')
sha256sums_aarch64=('f63bee85c29e3f4d74c8cf6e82158f9a237b43a242191e3408f41bca6175cf99')

package() {
  cd "warpr-$pkgver-$CARCH-linux"
  install -Dm755 warpr -t "$pkgdir/usr/bin/"
  install -Dm644 completions/warpr.bash "$pkgdir/usr/share/bash-completion/completions/warpr"
  install -Dm644 completions/_warpr "$pkgdir/usr/share/zsh/site-functions/_warpr"
  install -Dm644 completions/warpr.fish "$pkgdir/usr/share/fish/vendor_completions.d/warpr.fish"
  install -Dm644 README.md config.example.toml -t "$pkgdir/usr/share/doc/warpr/"
}
