# Maintainer: Wensheng Tang <sp3478 at gmail dot com>

pkgname=lowlat
_commit=870350cb453a621ba44b6a94158477c257cde01d
pkgver=0.1.0pre1.20261128
pkgrel=3
pkgdesc='Ultra-low-latency Linux remote desktop host speaking the Parsec protocol'
arch=('x86_64')
url='https://github.com/nomi-san/lowlat'
license=('MIT')
depends=(
  'glibc'
  'libgcc'
  'python'
  'systemd'
  'systemd-libs'
)
makedepends=('cargo')
optdepends=(
  'intel-media-driver: VA-API hardware video encoding on Intel GPUs (Broadwell+)'
  'iproute2: policy-routing sync on 100.64.0.0/10 CGNAT LANs alongside Tailscale'
  'libpulse: desktop audio capture via PulseAudio or PipeWire-Pulse'
  'libva: VA-API hardware video encoding (AMD / Intel)'
  'mesa: OpenGL/GBM color conversion and VA-API hardware encoding on AMD GPUs'
  'nftables: Tailscale ts-input LAN exemption on 100.64.0.0/10 CGNAT networks'
  'nvidia-utils: NVENC hardware video encoding and Vulkan conversion on NVIDIA GPUs'
  'pipewire-pulse: PulseAudio-compatible sound server on PipeWire'
  'vulkan-icd-loader: Vulkan color conversion and Vulkan Video hardware encoding'
  'vulkan-intel: Vulkan conversion and Vulkan Video encoding on Intel GPUs'
  'vulkan-radeon: Vulkan conversion and Vulkan Video encoding on AMD GPUs'
)
backup=('etc/lowlat/lowlatd.env')
options=('!lto' '!debug' '!emptydirs')
install="${pkgname}.install"
# 后续如需挂载本地定制补丁，直接放入本仓库并追加到 source=()，在 prepare() 中 patch -Np1 即可。
source=(
  "${pkgname}-${_commit}.tar.gz::https://github.com/nomi-san/lowlat/archive/${_commit}.tar.gz"
  'lowlat.modules-load.conf'
  'lowlat-cgnat-lan-sync'
  'lowlatd-cgnat.conf'
  '0001-fix-vulkan-dcc-import-and-seat-pulse.patch'
  '0002-fix-carrier-and-cgnat-lan-candidates.patch'
)
sha256sums=('a9419d1082f3558bf73b012ecf2fa43c3909dc270d2569c0a5f6c930c7d1e720'
            '6d4f276026477346cc0303ce4a75a4d67744b22bdea3b1c584842fcfcd1e985e'
            '39761fd94943c56f85929b029f10885012200866274a4c473e15cc55a0cf9ed0'
            'd05e2f8735633aeba66afa851bb070e8a3ca81885e0bdec13a5f2ee66b84c925'
            '4420cb07fff2a80e7cfdf75b39f3a366c183556380dc1cf0e5b2f5a2559270cb'
            'e5048080e56d6bd740bc950b837e0585b4bb722fa0094dd2022b7d55e866375b')

prepare() {
  cd "${srcdir}/${pkgname}-${_commit}"
  patch -Np1 -i "${srcdir}/0001-fix-vulkan-dcc-import-and-seat-pulse.patch"
  patch -Np1 -i "${srcdir}/0002-fix-carrier-and-cgnat-lan-candidates.patch"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "${srcdir}/${pkgname}-${_commit}"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release -p lowlatd
}

check() {
  cd "${srcdir}/${pkgname}-${_commit}"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo test --frozen -p lowlatd -p lowlat-net
}

package() {
  cd "${srcdir}/${pkgname}-${_commit}"

  install -Dm755 target/release/lowlatd "${pkgdir}/usr/bin/lowlatd"
  install -Dm755 scripts/kessel-login.py "${pkgdir}/usr/bin/lowlat-login"

  install -Dm640 packaging/lowlatd.env "${pkgdir}/etc/lowlat/lowlatd.env"

  install -Dm644 packaging/lowlatd.service "${pkgdir}/usr/lib/systemd/system/lowlatd.service"
  install -Dm644 "${srcdir}/lowlatd-cgnat.conf" \
    "${pkgdir}/usr/lib/systemd/system/lowlatd.service.d/10-cgnat-lan.conf"
  install -Dm644 packaging/lowlat-session.service "${pkgdir}/usr/lib/systemd/user/lowlat-session.service"
  install -Dm644 packaging/lowlat-tray.service "${pkgdir}/usr/lib/systemd/user/lowlat-tray.service"
  install -Dm644 packaging/70-lowlat-pads.rules "${pkgdir}/usr/lib/udev/rules.d/70-lowlat-pads.rules"
  install -Dm644 "${srcdir}/lowlat.modules-load.conf" "${pkgdir}/usr/lib/modules-load.d/lowlat.conf"

  install -Dm755 "${srcdir}/lowlat-cgnat-lan-sync" "${pkgdir}/usr/lib/lowlat/cgnat-lan-sync"
  install -Dm755 "${srcdir}/lowlat-cgnat-lan-sync" \
    "${pkgdir}/usr/lib/NetworkManager/dispatcher.d/90-lowlat-cgnat-lan"

  install -Dm644 packaging/sddm-10-wayland.conf.example \
    "${pkgdir}/usr/share/doc/${pkgname}/sddm-10-wayland.conf.example"
  install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
