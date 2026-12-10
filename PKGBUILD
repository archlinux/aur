# Maintainer: dalto <dalto at zetrian.org>

pkgbase=bcachefs-assistant-git
pkgname=(bcachefs-assistant-git bcachefs-assistant-cli-git)
pkgver=0.7.0.r0.g356cb71
pkgrel=1
pkgdesc='Manage bcachefs filesystems, subvolumes and snapshots'
arch=(x86_64 aarch64)
url='https://gitlab.com/zetrian-project/bcachefs-assistant'
license=(GPL-3.0-or-later)
makedepends=(git cargo cmake dbus pkgconf qt6-base qt6-svg qt6-tools)
checkdepends=(dbus libxml2)
options=(!debug)
source=("bcachefs-assistant::git+$url.git")
sha256sums=('SKIP')

pkgver() {
    cd bcachefs-assistant
    git describe --long --tags --abbrev=7 | sed 's/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
    cd bcachefs-assistant
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
    cd bcachefs-assistant
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo build --frozen --release -p bcfsa-helper -p bcfsa-cli
    cmake -S gui -B build-gui -DCMAKE_BUILD_TYPE=None -DCMAKE_INSTALL_PREFIX=/usr -DBCFSA_BUILD_TESTS=OFF
    cmake --build build-gui
}

check() {
    cd bcachefs-assistant
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo test --frozen --workspace -- --skip systemd_analyze_verifies_every_generated_timer
}

package_bcachefs-assistant-cli-git() {
    pkgdesc+=' (helper and command line tool)'
    depends=(dbus polkit bcachefs-tools util-linux rsync openssh)
    optdepends=('cronie: scheduled snapshots and jobs on systems without systemd')
    provides=("bcachefs-assistant-cli=${pkgver%%.r*}")
    conflicts=(bcachefs-assistant-cli)
    backup=(etc/bcachefs-assistant/bcachefs-assistant.toml)

    cd bcachefs-assistant
    ./install.sh DESTDIR="$pkgdir" PREFIX=/usr TARGETDIR="$PWD/target/release"
    ci/check-shipped-helper.sh "$pkgdir/usr/lib/bcachefs-assistant/bcachefs-assistant-helper" "$pkgdir/usr/bin/bcfsa"
}

package_bcachefs-assistant-git() {
    pkgdesc+=' (desktop application, tray status and notifications)'
    depends=("bcachefs-assistant-cli-git=$pkgver" dbus qt6-base qt6-svg)
    provides=("bcachefs-assistant=${pkgver%%.r*}")
    conflicts=(bcachefs-assistant)

    cd bcachefs-assistant
    DESTDIR="$pkgdir" cmake --install build-gui
}
