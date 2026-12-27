# Maintainer: Samueru-sama xdglawyer@outlook.com
pkgname=vulkan-vrooom
pkgver=0.1.0
pkgrel=1
pkgdesc="Vulkan Rust Out-of-Order Machine - Vulkan 1.4 ICD with Cranelift JIT (Software Rasterizer)"
arch=('x86_64' 'aarch64')
url="https://github.com/google/vrooom"
license=('Apache-2.0')
provides=('vulkan-driver')
conflicts=('vulkan-vrooom-git')
depends=('glibc' 'libgcc' 'libxcb' 'wayland' 'vulkan-icd-loader')
makedepends=('clang' 'rust' 'wayland-protocols')
source=("vrooom-$pkgver.tar.gz::https://github.com/google/vrooom/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('6cb116e7b2d4d70ea78e36bede9e1fe7610e28e3c86fd7256c3196bb7850be90')

build() {
    cd vrooom-$pkgver
    cargo build --release --locked -p vrooom-icd
}

package() {
    cd vrooom-$pkgver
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
