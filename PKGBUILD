# Maintainer: "Amhairghin" Oscar Garcia Amor (https://ogarcia.me

pkgbase=meshctl
pkgname=(meshctl meshctld meshctl-fake-meshtastic meshctl-fake-meshcore)
pkgver=0.25.0
pkgrel=1
pkgdesc='A lean control panel for your mesh radios'
arch=('aarch64' 'x86_64')
url='https://meshctl.ogarcia.me'
license=('GPL-3.0-or-later')
depends=('gcc-libs' 'glibc')
makedepends=('binaryen' 'cargo' 'git' 'rust-wasm' 'trunk' 'wasm-bindgen')
options=(!lto !debug)
source=("git+https://github.com/ogarcia/meshctl.git#tag=${pkgver}"
        'meshctld-system.service'
        'meshctld-user.service')
b2sums=('6d8f8587bb3c8107cdec42df300e6607d2b44ca2665f4751c1e553f6b902d9501e7767fa52fbacc9ecfac81f9c19f9919bea98ff3785cc9b35364a3e0009b0ca'
        '1daa7b67fa3eaf27c361ca0930627cd08a26211872310672977c4749fdad36035c75bd2d0ac31babe37ed50a5f223054121158b03336d58f930d53f08a1da467'
        '787786f5c377b8291eec8172dc64fe9ab542eda6dced233a0a37cbd6afa5f516d455e1503cd59c44208be04194eb314c0ef9528e3b191a9be62f296fcaa31595')

_tool_version() {
  # wasm-bindgen 0.2.130 → 0.2.130; wasm-opt version 134 (version_134) → 134
  "$1" --version | grep -oE '[0-9]+(\.[0-9]+)*' | head -n1
}

prepare() {
  cd ${pkgbase}
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked

  # trunk would download a wasm-bindgen of its own if the system's were not the
  # one the panel is built with; say so here, rather than half way through.
  local wanted
  wanted=$(grep -A1 '^name = "wasm-bindgen"$' Cargo.lock | sed -n 's/^version = "\(.*\)"$/\1/p')
  if [[ "$(_tool_version wasm-bindgen)" != "${wanted}" ]]; then
    error "wasm-bindgen ${wanted} is needed, $(_tool_version wasm-bindgen) is installed"
    return 1
  fi
}

build() {
  cd ${pkgbase}
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  export CARGO_NET_OFFLINE=true

  # The interface first: web/dist, which meshctld embeds as it is compiled.
  # Without makepkg's RUSTFLAGS, which are for this machine's binaries: cargo
  # would pass them on to the wasm32 target, whose linker, rust-lld, refuses
  # options meant for the system's (-Wl,--icf=safe).
  (
    unset RUSTFLAGS
    cd web
    TRUNK_TOOLS_WASM_BINDGEN=$(_tool_version wasm-bindgen) \
    TRUNK_TOOLS_WASM_OPT=version_$(_tool_version wasm-opt) \
      trunk build --release --offline
  )

  cargo build --frozen --release -p meshctld -p meshctl-cli -p meshctl-fakes
}

check() {
  cd ${pkgbase}
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo test --frozen -p meshctld -p meshctl-cli -p meshctl-fakes
}

package_meshctl() {
  pkgdesc='Command line for meshctl, through the API of its daemon'
  optdepends=('meshctld: the daemon, on this machine')

  cd ${pkgbase}
  install -Dm755 target/release/meshctl -t "${pkgdir}/usr/bin"
  install -Dm644 README.md -t "${pkgdir}/usr/share/doc/${pkgname}"
}

package_meshctld() {
  pkgdesc='A lean control panel for your mesh radios: the daemon, with its panel'
  optdepends=('meshctl: its command line')

  cd ${pkgbase}
  install -Dm755 target/release/meshctld -t "${pkgdir}/usr/bin"
  # Its settings, as any other: with `systemctl edit [--user] meshctld`.
  install -Dm644 "${srcdir}/meshctld-system.service" -t "${pkgdir}/usr/lib/systemd/system"
  install -Dm644 "${srcdir}/meshctld-user.service" "${pkgdir}/usr/lib/systemd/user/meshctld.service"
  install -Dm644 README.md CHANGELOG.md -t "${pkgdir}/usr/share/doc/${pkgname}"
}

package_meshctl-fake-meshtastic() {
  pkgdesc='A pretend Meshtastic radio, to work on meshctl without one'

  cd ${pkgbase}
  install -Dm755 target/release/fake-meshtastic -t "${pkgdir}/usr/bin"
  install -Dm644 fakes/README.md -t "${pkgdir}/usr/share/doc/${pkgname}"
  install -Dm644 fakes/examples/meshtastic.toml -t "${pkgdir}/usr/share/doc/${pkgname}/examples"
}

package_meshctl-fake-meshcore() {
  pkgdesc='A pretend MeshCore companion radio, to work on meshctl without one'

  cd ${pkgbase}
  install -Dm755 target/release/fake-meshcore -t "${pkgdir}/usr/bin"
  install -Dm644 fakes/README.md -t "${pkgdir}/usr/share/doc/${pkgname}"
  install -Dm644 fakes/examples/meshcore.toml -t "${pkgdir}/usr/share/doc/${pkgname}/examples"
}
