# Maintainer: zhiwei_zhurj <zhiwei.zhurj@gmail.com>
# AUR package: amzwv-bin
# Installs the static binaries published on GitHub Releases. The source
# package (amzwv) builds from a vendored tarball instead.
pkgname=amzwv-bin
pkgver=1.0.0
pkgrel=1
pkgdesc='Terminal calculator for Amazon freight, tax, labeling and discount costs'
arch=('x86_64' 'aarch64')
url='https://github.com/artillerymans/AmzWv'
license=('MIT')
depends=()
provides=('amzwv')
conflicts=('amzwv')
options=('!strip' '!debug')
source=(
  "LICENSE::https://github.com/artillerymans/AmzWv/releases/download/v$pkgver/LICENSE"
  "amzwv.1::https://github.com/artillerymans/AmzWv/releases/download/v$pkgver/amzwv.1"
)
source_x86_64=(
  "amzwv-linux-amd64::https://github.com/artillerymans/AmzWv/releases/download/v$pkgver/amzwv-linux-amd64"
)
source_aarch64=(
  "amzwv-linux-arm64::https://github.com/artillerymans/AmzWv/releases/download/v$pkgver/amzwv-linux-arm64"
)
# Checksums pinned to the v1.0.0 release assets.
sha256sums=('7b4fc7a1acba6f2f2a21078730294baff9dde027fbc9c0200fb5ead1f672c0ab'
            'e0b7ec07a41711d2bc44dbfb6edc6eabd8db4553be09f098f993ff64b0f65534')
sha256sums_x86_64=('1ff1f0680a61d376f6cdbb6fb013f53b07bfc0ce7f9a0c0932f9afba243f9663')
sha256sums_aarch64=('eae59e4be9eb694ae1a9341bbed767755f3a94c5ab5ea550acf9793092629284')

package() {
  local binary
  case "$CARCH" in
    x86_64) binary=amzwv-linux-amd64 ;;
    aarch64) binary=amzwv-linux-arm64 ;;
    *)
      echo "unsupported architecture: $CARCH" >&2
      exit 1
      ;;
  esac

  install -Dm755 "$srcdir/$binary" "$pkgdir/usr/bin/amzwv"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 "$srcdir/amzwv.1" "$pkgdir/usr/share/man/man1/amzwv.1"
}
