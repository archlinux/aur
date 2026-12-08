pkgname=augenblick-bin
pkgver=0.7.0
pkgrel=1
pkgdesc="Fullscreen eye-blink overlay for X11 and Wayland (binary package)"
arch=('x86_64' 'aarch64')
url="https://github.com/x71c9/augenblick"
license=('MIT')
depends=('glibc')
provides=('augenblick')
conflicts=('augenblick')

source=("augenblick-$pkgver-augenblick.service::https://raw.githubusercontent.com/x71c9/augenblick/v$pkgver/contrib/augenblick.service")
sha256sums=("a94ae797751377e9e751790ad944b0340f1c87dba0f27ae0cc2310c04f02fca0")

source_x86_64=("augenblick-x86_64-$pkgver.tar.gz::https://github.com/x71c9/augenblick/releases/download/v$pkgver/augenblick-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("augenblick-aarch64-$pkgver.tar.gz::https://github.com/x71c9/augenblick/releases/download/v$pkgver/augenblick-aarch64-unknown-linux-gnu.tar.gz")

sha256sums_x86_64=("11b18b381b7f364b98a979b070d9eca1a3980b29f34b600c32d37fb7fb0a4bfc")
sha256sums_aarch64=("57aed475bc0c78e6fbf4f85b351d92f47635bd3eee680b37f5bbd3f0423b2953")

package() {
  if [[ $CARCH == "x86_64" ]]; then
    tar -xzf "augenblick-x86_64-$pkgver.tar.gz"
  elif [[ $CARCH == "aarch64" ]]; then
    tar -xzf "augenblick-aarch64-$pkgver.tar.gz"
  fi
  install -Dm755 "augenblick" "$pkgdir/usr/bin/augenblick"
  install -Dm644 "augenblick-$pkgver-augenblick.service" "$pkgdir/usr/lib/systemd/user/augenblick.service"
}
