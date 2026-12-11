# Maintainer: Phapoom Saksri <hello@mindhas403.dev>
pkgname=somtum-launcher
pkgver=2.0.0
pkgrel=1
pkgdesc="Official launcher for somtum.fun (TumThai, TumThai!Next, osu!(stable) and legacy clients)"
arch=('x86_64' 'aarch64')
url="https://github.com/somtum-fun/somtum-launcher"
license=('MIT')
depends=('glibc' 'hicolor-icon-theme')
makedepends=('cargo')
optdepends=(
  'vulkan-icd-loader: GPU-accelerated UI and TumThai Vulkan renderer'
  'libglvnd: OpenGL renderer support'
  'wayland: native Wayland support'
  'libx11: X11 / XWayland support'
  'pipewire-pulse: low-latency audio'
  'fuse2: running TumThai AppImage builds'
  'wine: running osu!(stable) and 2008-2015 legacy clients'
)
options=('!lto')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/somtum-fun/somtum-launcher/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('77aa125f8209a06ee736a91996bd1a21b266ca43467ec6f30768041e4114785d')

prepare() {
  cd "${pkgname}-${pkgver}"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "${pkgname}-${pkgver}"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release --features packaged
}

package() {
  cd "${pkgname}-${pkgver}"

  install -Dm755 target/release/somtum "${pkgdir}/usr/bin/somtum"
  ln -s /usr/bin/somtum "${pkgdir}/usr/bin/somtum-launcher"

  install -Dm644 linux/packaging/fun.somtum.Launcher.desktop \
    "${pkgdir}/usr/share/applications/fun.somtum.Launcher.desktop"
  install -Dm644 linux/packaging/fun.somtum.TumThai.desktop \
    "${pkgdir}/usr/share/applications/fun.somtum.TumThai.desktop"
  install -Dm644 linux/packaging/fun.somtum.Launcher.metainfo.xml \
    "${pkgdir}/usr/share/metainfo/fun.somtum.Launcher.metainfo.xml"

  for size in 48 128 256; do
    install -Dm644 "linux/assets/somtum-launcher-${size}.png" \
      "${pkgdir}/usr/share/icons/hicolor/${size}x${size}/apps/somtum-launcher.png"
    install -Dm644 "linux/assets/tumthai-${size}.png" \
      "${pkgdir}/usr/share/icons/hicolor/${size}x${size}/apps/tumthai.png"
  done

  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
