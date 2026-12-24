# Maintainer: alejopek alejopek62@gmail.com
pkgname=sys-dashboard
pkgver=1.9.2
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
  'curl: update check in About'
  'xdg-utils: open links in the browser'
)
_commit=0127925b789956b058730dee0fee5e6ef0d08a09
_srcname="Sys-Dashboard--${_commit}"
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/${_commit}.tar.gz")
sha256sums=('6675d9d1a9e53762cf940562a0096e347ead25fc8c9500fb3098ecabb1c75ffb')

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
