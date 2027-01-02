# Maintainer: Your Name <you@example.com>
pkgname=ig-now
pkgver=2.5.7
pkgrel=1
pkgdesc="Desktop client for Instagram (Electron + Rust ig-now-backend on Linux)"
arch=('x86_64')
url="https://github.com/benedictusrey/IG-Now"
license=('custom') # Verify exact SPDX/license file in the release archive
depends=('electron' 'nodejs' 'glibc' 'gcc-libs')
optdepends=('ffmpeg: DASH H.264+AAC muxing, transcoding, and audio extraction')
makedepends=('cargo' 'npm' 'python')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('d40aa5e4ff5c77a475e21fce2f1f21b9108d7f8f4ac73a88766b5b6e4d3c6b5d')

package() {
  cd "${srcdir}/IG-Now-${pkgver}"

  install -Dm755 "src-tauri/target/release/examples/ig-now-backend" \
    "${pkgdir}/usr/lib/${pkgname}/ig-now-backend"

  # Install Electron app files (adjust subdirectories to match electron-linux/)
  install -dm755 "${pkgdir}/usr/lib/${pkgname}/app"
  cp -r electron-linux/* "${pkgdir}/usr/lib/${pkgname}/app/"

  # Launcher wrapper
  install -dm755 "${pkgdir}/usr/bin"
  cat > "${pkgdir}/usr/bin/${pkgname}" <<'EOF'
#!/usr/bin/env bash
exec electron /usr/lib/ig-now/app "$@"
EOF
  chmod 755 "${pkgdir}/usr/bin/${pkgname}"

  # License (if present in the tarball)
  if [[ -f LICENSE ]]; then
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  fi
}

build() {
  export CARGO_NET_OFFLINE=true
  cargo build --release --offline --manifest-path "${srcdir}/IG-Now-${pkgver}/src-tauri/Cargo.toml" \
    --example ig-now-backend
}
