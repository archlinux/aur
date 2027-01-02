# Maintainer: Aaron Roque Fonseca <https://github.com/aaronroquefonseca>
# TEMPLATE for AUR `linux-trackpad-driver` (stable source build).
#
# DO NOT publish this file directly. Placeholders 0.1.14 / 3ce4856676bb770c95ff58965339867354f257addd61bfdd6428fd3219d95be4
# are filled by packaging/arch/render-aur.sh once tag vX.Y.Z exists and the
# tag tarball digest is known. Publishing SKIP for an immutable release
# archive is forbidden. See packaging/arch/README.md for the contract.

pkgname=linux-trackpad-driver
pkgver=0.1.14
pkgrel=1
pkgdesc="Force click, haptic feedback and custom actions for the Apple Magic Trackpad, with experimental support for other touchpads"
arch=('x86_64' 'aarch64')
url="https://github.com/aaronroquefonseca/linux-trackpad-driver"
license=('MIT' 'Apache-2.0')
depends=('glibc' 'libgcc' 'systemd')
makedepends=('cargo')
optdepends=('libinput: pointer/palm processing for passthrough events and hwdb quirks (see INSTALL.md "hwdb note")'
            'linux-trackpad-driver-app: Trackpad Studio, a settings app')
# Stands in for the driver linux-trackpad-driver-app-bin asks for.
provides=("linux-trackpad-driver-bin=$pkgver")
conflicts=('linux-trackpad-driver-bin' 'linux-trackpad-driver-git')
backup=('etc/linux-trackpad-driver/config.toml')
install=ltd.install
source=("$pkgname-$pkgver.tar.gz::https://github.com/aaronroquefonseca/linux-trackpad-driver/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('3ce4856676bb770c95ff58965339867354f257addd61bfdd6428fd3219d95be4')

prepare() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's|host: ||p')"
}

build() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  LTD_BUILD_CHANNEL=stable cargo build --frozen --release --all-features
}

check() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  LTD_BUILD_CHANNEL=stable cargo test --frozen --all-features
}

package() {
  cd "$pkgname-$pkgver"

  install -Dm755 "target/release/ltd" "${pkgdir}/usr/bin/ltd"
  install -Dm644 "config/default.toml" "${pkgdir}/etc/linux-trackpad-driver/config.toml"
  install -Dm644 "udev/99-linux-trackpad-driver.rules" "${pkgdir}/usr/lib/udev/rules.d/99-linux-trackpad-driver.rules"
  install -Dm644 "systemd/linux-trackpad-driver.service" "${pkgdir}/usr/lib/systemd/system/linux-trackpad-driver.service"
  install -Dm644 "systemd/linux-trackpad-driver-reconnect@.service" "${pkgdir}/usr/lib/systemd/system/linux-trackpad-driver-reconnect@.service"
  install -Dm644 "systemd/linux-trackpad-driver-resume.service" "${pkgdir}/usr/lib/systemd/system/linux-trackpad-driver-resume.service"
  install -Dm755 "systemd/system-sleep/ltd-resume" "${pkgdir}/usr/lib/systemd/system-sleep/ltd-resume"
  install -Dm644 "LICENSE-MIT" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-MIT"
  install -Dm644 "LICENSE-APACHE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-APACHE"
}
