pkgname=gpk-bin
pkgver=0.7.1
pkgrel=1
pkgdesc="TUI dashboard that unifies 34 package managers into one searchable view"
arch=('x86_64' 'aarch64')
url="https://github.com/neur0map/glazepkg"
license=('GPL-3.0-or-later')
depends=()
provides=('gpk')
conflicts=('gpk')
source_x86_64=("https://github.com/neur0map/glazepkg/releases/download/v0.7.1/gpk-linux-amd64")
source_aarch64=("https://github.com/neur0map/glazepkg/releases/download/v0.7.1/gpk-linux-arm64")
sha256sums_x86_64=("437da45f4b2ce5621ae1b24cb53bb6ef74482b5ffe4580154af831c72012cf9a")
sha256sums_aarch64=("0522c791610fdab046fa6f8b142caaeccc9c6da72798941a7ba41d8c72a2a981")
package() {
  if   [[ "$CARCH" == "x86_64"  ]]; then install -Dm755 "gpk-linux-amd64" "${pkgdir}/usr/bin/gpk"
  elif [[ "$CARCH" == "aarch64" ]]; then install -Dm755 "gpk-linux-arm64" "${pkgdir}/usr/bin/gpk"
  fi
}
