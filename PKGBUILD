# Maintainer: dalto <dalto at zetrian.org>

pkgbase=bcachefs-assistant
pkgname=(bcachefs-assistant bcachefs-assistant-cli)
pkgver=0.7.0
pkgrel=2
pkgdesc='Manage bcachefs filesystems, subvolumes and snapshots'
arch=(x86_64 aarch64)
url='https://gitlab.com/zetrian-project/bcachefs-assistant'
license=(GPL-3.0-or-later)
makedepends=(cargo cmake dbus pkgconf qt6-base qt6-svg qt6-tools)
checkdepends=(dbus libxml2)
options=(!debug)
source=("$pkgbase-$pkgver.tar.gz::$url/-/archive/$pkgver/$pkgbase-$pkgver.tar.gz")
sha256sums=('9e4c47dfbaa411827d766c786c8c235e4fad434b415fd97f5be28300a2f72aac')

prepare() {
    cd "$pkgbase-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
    cd "$pkgbase-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo build --frozen --release -p bcfsa-helper -p bcfsa-cli
    cmake -S gui -B build-gui -DCMAKE_BUILD_TYPE=None -DCMAKE_INSTALL_PREFIX=/usr -DBCFSA_BUILD_TESTS=OFF
    cmake --build build-gui
}

check() {
    cd "$pkgbase-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo test --frozen --workspace -- --skip systemd_analyze_verifies_every_generated_timer
}

package_bcachefs-assistant-cli() {
    pkgdesc+=' (helper and command line tool)'
    depends=(dbus polkit bcachefs-tools util-linux rsync openssh)
    optdepends=('cronie: scheduled snapshots and jobs on systems without systemd')
    backup=(etc/bcachefs-assistant/bcachefs-assistant.toml)

    cd "$pkgbase-$pkgver"
    ./install.sh DESTDIR="$pkgdir" PREFIX=/usr TARGETDIR="$PWD/target/release"
    ci/check-shipped-helper.sh "$pkgdir/usr/lib/bcachefs-assistant/bcachefs-assistant-helper" "$pkgdir/usr/bin/bcfsa"
}

package_bcachefs-assistant() {
    pkgdesc+=' (desktop application, tray status and notifications)'
    depends=("bcachefs-assistant-cli=$pkgver" dbus qt6-base qt6-svg)

    cd "$pkgbase-$pkgver"
    DESTDIR="$pkgdir" cmake --install build-gui
}
