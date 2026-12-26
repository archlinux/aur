# Maintainer: jandrus <jlandrus@protonmail.com>
pkgbase=seebeck
pkgname=('seebeck-node' 'seebeck-monitor')
pkgver=0.2.1
pkgrel=1
pkgdesc="Agent-first, zero-Docker Linux hardware fleet monitor (stateless HTTP GET node + central monitor)"
arch=('x86_64' 'aarch64')
url="https://github.com/jandrus/seebeck"
license=('AGPL-3.0-only')
makedepends=('cargo' 'nodejs' 'npm') # a C compiler for SQLite comes with base-devel
options=('!lto')
source=("${pkgbase}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('48f264c518984a6a91836317a11ec267585e372a51226b024f2c4581a1b223a1')

prepare() {
  cd "${pkgbase}-${pkgver}"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "${pkgbase}-${pkgver}"
  (cd web && npm ci && npm run build)
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release --workspace
}

check() {
  cd "${pkgbase}-${pkgver}"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo test --frozen --workspace
}

package_seebeck-node() {
  pkgdesc="Seebeck stateless, strictly read-only HTTP GET Linux hardware telemetry daemon"
  depends=('glibc')
  optdepends=(
    'nvidia-utils: NVIDIA GPU telemetry via runtime-loaded libnvidia-ml.so.1'
    'hwdata: PCI ID database for human-friendly AMD GPU names'
  )
  backup=('etc/seebeck/node.toml')
  install=seebeck-node.install

  cd "${pkgbase}-${pkgver}"
  install -Dm755 target/release/seebeck-node "${pkgdir}/usr/bin/seebeck-node"
  install -Dm644 packaging/config/node.toml "${pkgdir}/etc/seebeck/node.toml"
  install -Dm644 packaging/systemd/seebeck-node.service "${pkgdir}/usr/lib/systemd/system/seebeck-node.service"
  install -Dm644 packaging/sysusers/seebeck-node.conf "${pkgdir}/usr/lib/sysusers.d/seebeck-node.conf"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 NOTICE "${pkgdir}/usr/share/licenses/${pkgname}/NOTICE"
  install -Dm644 THIRD-PARTY-NOTICES "${pkgdir}/usr/share/licenses/${pkgname}/THIRD-PARTY-NOTICES"
}

package_seebeck-monitor() {
  pkgdesc="Seebeck central hardware fleet monitor, embedded Web UI, Telegram and email alerts, CLI & MCP server"
  depends=('glibc')
  backup=('etc/seebeck/monitor.toml')
  install=seebeck-monitor.install

  cd "${pkgbase}-${pkgver}"
  install -Dm755 target/release/seebeck "${pkgdir}/usr/bin/seebeck"
  install -Dm644 packaging/config/monitor.toml "${pkgdir}/etc/seebeck/monitor.toml"
  install -Dm644 packaging/systemd/seebeck-monitor.service "${pkgdir}/usr/lib/systemd/system/seebeck-monitor.service"
  install -Dm644 packaging/sysusers/seebeck-monitor.conf "${pkgdir}/usr/lib/sysusers.d/seebeck-monitor.conf"
  install -Dm644 packaging/tmpfiles/seebeck.conf "${pkgdir}/usr/lib/tmpfiles.d/seebeck.conf"
  install -Dm644 skills/seebeck/SKILL.md "${pkgdir}/usr/share/seebeck/SKILL.md"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 NOTICE "${pkgdir}/usr/share/licenses/${pkgname}/NOTICE"
  install -Dm644 THIRD-PARTY-NOTICES "${pkgdir}/usr/share/licenses/${pkgname}/THIRD-PARTY-NOTICES"
}
