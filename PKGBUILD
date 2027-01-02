# Maintainer: ivlev.dev <ai@itegroup.ru>

pkgname=rustyclam
pkgver=0.1.3
pkgrel=1
pkgdesc="Antivirus for Linux desktop powered by ClamAV with real-time and on-access protection"
arch=('x86_64' 'aarch64')
url="https://github.com/ivlev-dev/rustyclam"
license=('GPL-2.0-only' 'Apache-2.0' 'MIT' 'OFL-1.1')
depends=('clamav' 'wayland' 'libxkbcommon' 'fontconfig' 'vulkan-icd-loader' 'glibc' 'gcc-libs' 'libmspack')
makedepends=('cargo' 'rust' 'pkgconf' 'clang' 'cmake' 'vulkan-headers')
source=("$pkgname-$pkgver.tar.gz::https://github.com/ivlev-dev/rustyclam/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('278ae98109d9cdb7cbaa02857139a3d6512283d510e4681d85e66bb7d4e311cd')
backup=('etc/rustyclam/helper.json')
install=rustyclam.install

build() {
  cd "$pkgname-$pkgver"
  export RUSTFLAGS="${RUSTFLAGS:-} -C target-cpu=native"
  export CARGO_PROFILE_RELEASE_LTO="${CARGO_PROFILE_RELEASE_LTO:-thin}"
  export CARGO_PROFILE_RELEASE_CODEGEN_UNITS="${CARGO_PROFILE_RELEASE_CODEGEN_UNITS:-1}"
  cargo build --release --locked -p rustyclam-app -p rustyclam-daemon -p rustyclam-helper
}

package() {
  cd "$pkgname-$pkgver"

  install -Dm755 target/release/rustyclam "$pkgdir/usr/bin/rustyclam"
  install -Dm755 target/release/rustyclamd "$pkgdir/usr/bin/rustyclamd"
  install -Dm755 target/release/rustyclam-helper "$pkgdir/usr/bin/rustyclam-helper"

  install -Dm644 assets/icons/rustyclam.svg \
    "$pkgdir/usr/share/icons/hicolor/scalable/apps/rustyclam.svg"
  install -Dm644 packaging/rustyclam.desktop \
    "$pkgdir/usr/share/applications/rustyclam.desktop"

  install -Dm644 packaging/rustyclamd.service \
    "$pkgdir/usr/lib/systemd/user/rustyclamd.service"
  sed -i 's|%h/.local/bin/rustyclamd|/usr/bin/rustyclamd|g' \
    "$pkgdir/usr/lib/systemd/user/rustyclamd.service"

  install -Dm644 packaging/rustyclam-helper.service \
    "$pkgdir/usr/lib/systemd/system/rustyclam-helper.service"
  sed -i 's|/usr/local/bin/rustyclam-helper|/usr/bin/rustyclam-helper|g' \
    "$pkgdir/usr/lib/systemd/system/rustyclam-helper.service"

  install -dm755 \
    "$pkgdir/usr/lib/systemd/user/default.target.wants" \
    "$pkgdir/usr/lib/systemd/system/multi-user.target.wants"
  ln -s ../rustyclamd.service \
    "$pkgdir/usr/lib/systemd/user/default.target.wants/rustyclamd.service"
  ln -s ../rustyclam-helper.service \
    "$pkgdir/usr/lib/systemd/system/multi-user.target.wants/rustyclam-helper.service"

  install -dm755 "$pkgdir/etc/rustyclam"
  install -m600 packaging/rustyclam-helper.json.example \
    "$pkgdir/etc/rustyclam/helper.json"
  install -dm755 "$pkgdir/var/lib/rustyclam" "$pkgdir/var/lib/rustyclam/reports"
  install -dm700 "$pkgdir/var/lib/rustyclam/quarantine"

  ln -s libmspack.so.0 "$pkgdir/usr/lib/libclammspack.so.0"

  install -Dm644 packaging/rustyclam-helper.json.example \
    "$pkgdir/usr/share/rustyclam/helper.json.example"

  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 crates/protocol/LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE-PROTOCOL"
  install -Dm644 crates/app/LICENSE-APACHE "$pkgdir/usr/share/licenses/$pkgname/LICENSE-APP"
  install -Dm644 crates/app/assets/fonts/OFL.txt "$pkgdir/usr/share/licenses/$pkgname/OFL.txt"
}
