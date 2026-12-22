# Maintainer: le0nxx <le0nxx@users.noreply.github.com>
pkgname=vodka-bin
_pkgbase=vodka
pkgver=0.9.0
pkgrel=1
pkgdesc='High-performance Windows D3D12 Xbox Series compatibility layer and launcher for Grand Theft Auto VI (Linux build)'
arch=('x86_64')
url='https://github.com/skuza-oss/vodka'
license=('GPL-3.0-or-later')
depends=('bash' 'coreutils' 'curl' 'cabextract' 'umu-launcher' 'gtk3' 'webkit2gtk-4.1' 'hicolor-icon-theme')
optdepends=(
  'proton-ge-custom-bin: GE-Proton runtime (or Proton Experimental via Steam)'
  'nvidia-utils: Vulkan and ray tracing on NVIDIA GPUs'
  'vulkan-radeon: Vulkan on AMD GPUs'
)
provides=("$_pkgbase")
conflicts=("$_pkgbase")
options=(!strip !debug)

install='vodka-bin.install'
source=(
  "vodka-linux-${pkgver}.tar.gz::https://github.com/skuza-oss/vodka/releases/download/v${pkgver}/vodka-linux-x86_64.tar.gz"
  'vodka-launcher.sh'
  'vodka.sh'
  'vodka.desktop'
  'vodka.png'
)
sha256sums=(
  'eda3f33d04eb7b6f9958e79f3506164c8d3b6e3cfeaef044d84f57b8b198d5cf'
  'SKIP'
  'SKIP'
  'SKIP'
  'SKIP'
)

package() {
  install -dm755 "$pkgdir/opt/$_pkgbase"
  bsdtar -xf "$srcdir/vodka-linux-${pkgver}.tar.gz" -C "$pkgdir/opt/$_pkgbase" --strip-components=1

  chmod 755 "$pkgdir/opt/$_pkgbase/linux/"*.sh
  chmod -R a+rwX "$pkgdir/opt/$_pkgbase"

  install -Dm755 "$srcdir/vodka-launcher.sh" "$pkgdir/usr/bin/vodka-launcher"
  install -Dm755 "$srcdir/vodka.sh" "$pkgdir/usr/bin/vodka"
  install -Dm644 "$srcdir/vodka.desktop" "$pkgdir/usr/share/applications/vodka.desktop"
  install -Dm644 "$srcdir/vodka.png" "$pkgdir/usr/share/icons/hicolor/128x128/apps/vodka.png"
  install -Dm644 "$pkgdir/opt/$_pkgbase/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
