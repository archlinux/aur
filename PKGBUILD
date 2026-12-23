# Maintainer: alejopek alejopek62@gmail.com
pkgname=sys-dashboard
pkgver=1.8.0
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
  'polkit: allow reading CPU and GPU power'
  'librsvg: SVG application icons'
  'curl: update check in About'
  'xdg-utils: open links in the browser'
)
_commit=bbdd9bf0f28c62ba01159d90859ac2e917b5cc52
_srcname="Sys-Dashboard--${_commit}"
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/${_commit}.tar.gz")
sha256sums=('a53160ede62e0548f04b9bc5c6d285995bff74b1f129ac3539183e6fa92d3666')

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
