# SPDX-FileCopyrightText: Arch Linux contributors
# SPDX-License-Identifier: 0BSD

# Maintainer: peippo <christoph.fink@gmail.com>

pkgname=martin
replaces=("martin-cp")

pkgdesc="A tile server able to generate and serve vector tiles on the fly"
url="https://maplibre.org/martin/"

_git_organisation=maplibre

pkgver=2.0.0
pkgrel=2
_tag="martin-v${pkgver}"

arch=("x86_64" "i686")
license=("Apache-2.0 OR MIT")

depends=(
    "bash"
    "freetype2"
    "glibc"
    "libgcc"
)
makedepends=(
    "cargo"
    "ccache"
    "cmake"
    "curl"
    "fontconfig"
    "git"
    "glfw"
    "glslang"
    "icu"
    "libjpeg-turbo"
    "libpng"
    "libuv"
    "libwebp"
    "mesa"
    "npm"
    "pkgconf"
    "vulkan-mesa-layers"
    "zlib"
)

options=("!lto")
backup=("etc/martin/config.yaml")

source=(
    "${pkgname}-${pkgver}.tar.gz::https://github.com/${_git_organisation}/${pkgname}/archive/refs/tags/${_tag}.tar.gz"
    "${pkgname}-${pkgver}-LICENSE-APACHE::https://github.com/${_git_organisation}/${pkgname}/raw/refs/tags/${_tag}/LICENSE-APACHE"
    "${pkgname}-${pkgver}-LICENSE-MIT::https://github.com/${_git_organisation}/${pkgname}/raw/refs/tags/${_tag}/LICENSE-MIT"
    "martin.service"
    "martin.sysusers.d"
    "martin-config.yaml"
    "martin-cp"
)
b2sums=(
    "8731cb1e31965604b2542626b4c75518fbed062f9ad7ebec0a4843f545a90963ecb30f5db53bb7b94d4ce18365a1151dc911360ed18b82c1cda792b8def138b3"
    "cb5ba44d3653218aa76bc8b1d7c1d26b3a72dd35da7490d430a5dda727e9750015c28206d8d7e7c29701dd0c3d24198ff159f2566aff72f9f6edb1f493c0a968"
    "fc19c34e958648930a8d8cc56542ffd8eabdea36954d61e9e2f8c6b7f48bef66a61233c5097a5b4f40b79321bfb16b8ef445de0460af115413f7fd3dea825bc9"
    "c3b79402f4ae27fd46915e5aab9efb7722ccc2c1d37155119c32e59fce695b784b98bf83aa46e80f6a83756850b8794ee0752eaebd9a9001d48b0f4d5ae791ca"
    "24e80b2adf58036276b6026e41914bc4ee4ca107f8a7bb62afc271273d975997632130a21a400819d9182a28e68309c814fcb908c2edcfd05ae2ff23209c4f24"
    "e13928d24f652f27b97590512051bf19937f2964c5d92d43c9f3b77b89bb846725c2172e15c532d422a27aa52c7f02d70549f5a524f5ea7b46b4824a16b07d12"
    "eb83a589826f4248c2698d965d791a423f54d7a18d37528b0cab3b1381bd46844a9fd644d6d73c5a2a31d34c5b542fd4e3db839b9ea0dc57189a97a73e1a0a4d"
)

prepare() {
    cd "${srcdir}/${pkgname}-${_tag}"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target host-tuple
}

build() {
    cd "${srcdir}/${pkgname}-${_tag}"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    export CFLAGS=
    cargo build --frozen --release --package martin
}

# check() {
#     cd "${srcdir}/${pkgname}-${_tag}"
#     export RUSTUP_TOOLCHAIN=stable
#     cargo test --frozen
# }

package() {
    cd "${srcdir}/${pkgname}-${_tag}"
    install -Dm 0755 \
        "target/release/martin" \
        "${pkgdir}/usr/bin/martin"
    install -Dm 0644 \
        "README.md" \
        "${pkgdir}/usr/share/docs/martin/README.md"

    cd "${srcdir}"
    install -Dm 0755 \
        "martin-cp" \
        "${pkgdir}/usr/bin/martin-cp"
    install -Dm 0644 \
        "${pkgname}.service" \
        "${pkgdir}/usr/lib/systemd/system/martin.service"
    install -Dm 0644 \
        "${pkgname}.sysusers.d" \
        "${pkgdir}/usr/lib/sysusers.d/martin.conf"
    install -Dm 0644 \
        "${pkgname}-config.yaml" \
        "${pkgdir}/etc/martin/config.yaml"
    install -Dm 0644 \
        "${pkgname}-${pkgver}-LICENSE-APACHE" \
        "${pkgdir}/usr/share/licenses/martin/LICENSE-APACHE"
    install -Dm 0644 \
        "${pkgname}-${pkgver}-LICENSE-MIT" \
        "${pkgdir}/usr/share/licenses/martin/LICENSE-MIT"
}
