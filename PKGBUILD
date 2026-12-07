# SPDX-FileCopyrightText: Arch Linux contributors
# SPDX-License-Identifier: 0BSD

# Maintainer: peippo <christoph.fink@gmail.com>

pkgname=kei

pkgdesc="Fast, parallel photo sync from the cloud to local storage"
url="https://github.com/rhoopr/kei"

pkgver=0.30.0
pkgrel=2

arch=("x86_64" "i686")
license=("MIT")

depends=(
    "gcc-libs"
    "glibc"
)
makedepends=(
    "cargo"
)
checkdepends=(
    "git"
)

options=("!lto")

source=(
    "${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz"
    "${pkgname}-${pkgver}-LICENSE::${url}/raw/refs/tags/v${pkgver}/LICENSE"
    "systemd-user-kei.service"
)
b2sums=(
    "1aeb337ed982e821fb5bda5f145477eb5cdf6ccf410b53c5850d6329d943089fcac0f083edd81cd00fbc6a864804f37132e455333711e5d47417fc0dc1e5b387"
    "f6dc0928cf8b2e32a43f51600dfb1bd3ab5d8794b2c259a9171ace0d2d6aad28012a6561193c80a7b58a2f81384c67773d7ded7d60c19a8f14f7f7672f87e373"
    "50d69ee7de65487aecc3643a304fdc3facaf2ec15e4abee685c83e88e61a1ddc84494bdf979c4105fb3ba0f42c35d56f2f7513d1056763a764c7af51387726bf"
)

prepare() {
    cd "${srcdir}"/${pkgname}-${pkgver}
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
    cd "${srcdir}"/${pkgname}-${pkgver}
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    export CFLAGS=
    cargo build --frozen --release --all-features --package kei
}

check() {
    cd "${srcdir}"/${pkgname}-${pkgver}
    export RUSTUP_TOOLCHAIN=stable
    cargo test --frozen  --  \
        --skip "credential::tests::public_api_delete_clears_credential" \
        --skip "full_test_finalize_emits_metrics_and_cleans_staging" \
        --skip "full_test_live_dispatch_reaches_lookup_only_and_propagates_failure" \
        --skip "full_test_offline_dispatch_preserves_features_and_checks_scenario_filters" \
        --skip "full_test_live_dispatch_runs_every_live_suite_and_propagates_failure" \
        --skip "password_clear_on_empty_store_errors" \
        --skip "password_clear_without_stored_credential_errors"
}

package() {
    cd "${srcdir}"/${pkgname}-${pkgver}
    install -Dm 0755 \
        "target/release/kei" \
        "${pkgdir}/usr/bin/kei"
    install -Dm 0644 \
        "example.config.toml" \
        "docs"/*.md \
        -t "${pkgdir}/usr/share/docs/${pkgname}/"

    cd "${srcdir}"
    install -Dm 0644 \
        "${pkgname}-${pkgver}-LICENSE" \
        "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm 0644 \
        "systemd-user-kei.service" \
        "${pkgdir}/usr/lib/systemd/user/kei.service"
}
