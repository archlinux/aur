# Maintainer: Samueru-sama xdglawyer@outlook.com
pkgname=vulkan-vrooom-git
pkgver=0.1.0.r106.g3358640
pkgrel=1
pkgdesc="Vulkan Rust Out-of-Order Machine - Vulkan 1.4 ICD with Cranelift JIT (Software Rasterizer)"
arch=('x86_64' 'aarch64')
url="https://github.com/google/vrooom"
license=('Apache-2.0')
provides=('vulkan-driver')
depends=('glibc' 'libgcc' 'libxcb' 'wayland' 'vulkan-icd-loader')
makedepends=('clang' 'rust' 'wayland-protocols')
source=("vrooom::git+https://github.com/google/vrooom.git")
sha256sums=('SKIP')

pkgver() {
    cd vrooom
    if git describe --tags --long --abbrev=7 >/dev/null 2>&1; then
        git describe --tags --long --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
    else
        local _ver
        _ver=$(sed -n 's/^version = "\([^"]*\)"/\1/p' Cargo.toml | head -n 1)
        printf '%s.r%s.g%s' "$_ver" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
    fi
}

build() {
    cd vrooom
    cargo build --release --locked -p vrooom-icd
}

package() {
    cd vrooom
    install -Dm755 target/release/libvulkan_vrooom.so "${pkgdir}"/usr/lib/libvulkan_vrooom.so
    install -Dm644 LICENSE "${pkgdir}"/usr/share/licenses/"${pkgname}"/LICENSE

    local api_version
    api_version=$(sed -n 's/.*VK_HEADER_VERSION_COMPLETE_STR: &str = "\(.*\)";/\1/p' crates/vrooom-vk/src/generated/dispatch.rs)
    install -d "${pkgdir}"/usr/share/vulkan/icd.d
    sed -e "s|@LIBRARY_PATH@|/usr/lib/libvulkan_vrooom.so|g" \
        -e "s|@API_VERSION@|${api_version}|g" \
        vrooom_icd.json.in > "${pkgdir}"/usr/share/vulkan/icd.d/vrooom_icd.json
    chmod 644 "${pkgdir}"/usr/share/vulkan/icd.d/vrooom_icd.json
}
