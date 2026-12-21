# Maintainer: alejopek alejopek62@gmail.com
pkgname=sys-dashboard
pkgver=1.2.0
pkgrel=1
pkgdesc="Native desktop system monitor written in Rust"
arch=('x86_64' 'aarch64')
url="https://github.com/Alejopek/Sys-Dashboard-"
license=('ISC')
options=('!lto')
depends=('gcc-libs' 'hicolor-icon-theme' 'libglvnd' 'libx11' 'libxcb' 'libxkbcommon' 'wayland')
makedepends=('cargo' 'pkgconf' 'wayland-protocols')
optdepends=(
  'iproute2: network interface listing via ip'
  'iputils: latency and jitter checks via ping'
  'pipewire-audio: interface sounds via pw-play'
  'libpulse: interface sounds via paplay'
  'vulkan-icd-loader: Vulkan rendering backend'
)
_commit=e3f3527612aabe4870116dba86ad0e7b9b0099e7
_srcname="Sys-Dashboard--${_commit}"
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/${_commit}.tar.gz")
sha256sums=('7fa9a08b092dceb7d8e78353a6fefcd1ca851fa8a6edc8acbd3c26c8a5659316')

build() {
  cd "${_srcname}"
  cargo build --release --locked
}

package() {
  cd "${_srcname}"
  install -Dm755 "${CARGO_TARGET_DIR:-target}/release/sys-dashboard" "$pkgdir/usr/bin/sys-dashboard"
  while IFS= read -r -d '' icon; do
    install -Dm644 "$icon" "$pkgdir/usr/share/icons/${icon#assets/}"
  done < <(find assets/hicolor -type f -print0)
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 sys-dashboard.desktop "$pkgdir/usr/share/applications/sys-dashboard.desktop"
}
