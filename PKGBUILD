# Maintainer: alejopek alejopek62@gmail.com
pkgname=sys-dashboard
pkgver=1.3.0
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
_commit=5fa124c1fd66416b08ba8b3bd7bda694462384d4
_srcname="Sys-Dashboard--${_commit}"
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/${_commit}.tar.gz")
sha256sums=('9e90666e1b0a469c812d182f9e5fbfd65f57ba0f04830df901f4a1976992aa7e')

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
