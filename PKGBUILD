# Maintainer: Brendan Le Foll <brendan@fridu.org>

pkgname=indora
pkgver=0.1.1
pkgrel=1
pkgdesc='Open-source indoor cycling and rowing game for smart trainers'
arch=('x86_64')
url='https://github.com/indora-world/indora'
license=('AGPL-3.0-or-later')
depends=(
  'dbus'
  'glibc'
  'godot'
  'hicolor-icon-theme'
  'libgcc'
  'libglvnd'
  'libpipewire'
  'libxcb'
  'libxrandr'
  'mesa'
  'sh'
  'wayland'
)
makedepends=(
  'cargo'
  'clang'
  'python'
)
optdepends=(
  # it's a strong depend, the whole thing is a bit pointless without it!
  'bluez: Bluetooth LE smart trainer, heart rate, and sensor support'
)
options=('!lto')
source=(
  "${pkgname}-${pkgver}.tar.gz::https://github.com/indora-world/indora/archive/refs/tags/v${pkgver}.tar.gz"
  'indora.sh'
)
sha256sums=('e35bce6f7347b3dfbc8e8910a8941522a2744070d79169937189410a1d1e10b7'
            '783a5249d9026a6a5079fc1f72ced02c611f9956f73b584633e662e3b5d1e244')

prepare() {
  cd "${pkgname}-${pkgver}"

  # Resolve the GDExtension next to Indora.pck when launched via system godot --main-pack.
  sed -i \
    -e 's|^linux\.debug\.x86_64 = .*|linux.debug.x86_64 = "res://libindora_native.so"|' \
    -e 's|^linux\.release\.x86_64 = .*|linux.release.x86_64 = "res://libindora_native.so"|' \
    game/native/indora_native.gdextension

  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc --print host-tuple)" --manifest-path native/Cargo.toml
}

build() {
  cd "${pkgname}-${pkgver}"

  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  export RUSTFLAGS="${RUSTFLAGS:-} --remap-path-prefix=${srcdir}=/usr/src/debug/${pkgname}"
  (
    cd native
    cargo build --frozen --release
  )

  # Make the release GDExtension available where indora_native.gdextension expects it during import/export.
  install -Dm755 native/target/release/libindora_native.so game/libindora_native.so

  python packaging/stamp_version.py "${pkgver}"

  export XDG_CONFIG_HOME="${srcdir}/.xdg/config"
  export XDG_DATA_HOME="${srcdir}/.xdg/data"
  export XDG_CACHE_HOME="${srcdir}/.xdg/cache"
  mkdir -p "${XDG_CONFIG_HOME}" "${XDG_DATA_HOME}" "${XDG_CACHE_HOME}" build/linux

  godot --headless --path game --import
  (
    set -o pipefail
    godot --headless --path game --export-pack "Linux" "../build/linux/Indora.pck" 2>&1 | tee export.log
  )
  if grep -q 'SCRIPT ERROR' export.log; then
    echo 'Godot export reported script errors' >&2
    return 1
  fi
}

check() {
  cd "${pkgname}-${pkgver}"

  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  export RUSTFLAGS="${RUSTFLAGS:-} --remap-path-prefix=${srcdir}=/usr/src/debug/${pkgname}"
  (
    cd native
    cargo test --frozen --release
  )
}

package() {
  cd "${pkgname}-${pkgver}"

  install -Dm755 "${srcdir}/indora.sh" "${pkgdir}/usr/bin/indora"
  install -Dm644 build/linux/Indora.pck "${pkgdir}/usr/lib/indora/Indora.pck"
  install -Dm755 native/target/release/libindora_native.so "${pkgdir}/usr/lib/indora/libindora_native.so"

  install -Dm644 packaging/linux/world.indora.Indora.desktop \
    "${pkgdir}/usr/share/applications/world.indora.Indora.desktop"
  install -Dm644 packaging/linux/world.indora.Indora.metainfo.xml \
    "${pkgdir}/usr/share/metainfo/world.indora.Indora.metainfo.xml"

  install -Dm644 game/icon.svg \
    "${pkgdir}/usr/share/icons/hicolor/scalable/apps/world.indora.Indora.svg"
  for size in 64 128 256 512; do
    install -Dm644 "packaging/icons/hicolor/${size}x${size}/apps/world.indora.Indora.png" \
      "${pkgdir}/usr/share/icons/hicolor/${size}x${size}/apps/world.indora.Indora.png"
  done

  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 THIRD_PARTY_NOTICES.md "${pkgdir}/usr/share/licenses/${pkgname}/THIRD_PARTY_NOTICES.md"
  install -Dm644 THIRD_PARTY_LICENSES.md "${pkgdir}/usr/share/licenses/${pkgname}/THIRD_PARTY_LICENSES.md"

  install -Dm644 packaging/linux/99-indora-btusb.rules \
    "${pkgdir}/usr/share/doc/${pkgname}/99-indora-btusb.rules"
}
