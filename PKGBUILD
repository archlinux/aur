# Maintainer: Samueru-sama xdglawyer@outlook.com

pkgname=vulkan-vrooom
pkgver=0.1.1
pkgrel=1
pkgdesc="Vulkan Rust Out-of-Order Machine - Vulkan 1.4 ICD with Cranelift JIT (Software Rasterizer)"
arch=('x86_64' 'aarch64')
url="https://github.com/google/vrooom"
license=('Apache-2.0')
provides=('vulkan-driver')
conflicts=('vulkan-vrooom-git')
depends=('glibc' 'libgcc' 'libxcb' 'wayland' 'vulkan-icd-loader')
makedepends=('cargo' 'rust' 'git' 'clang' 'wayland-protocols')
source=("$pkgname::git+https://github.com/google/vrooom.git#tag=v$pkgver")
sha256sums=('SKIP')

build() {
  cd "$srcdir"/"$pkgname"
  cargo build --release --locked -p vrooom-icd
}

package() {
  cd "$srcdir"/"$pkgname"
  install -Dm755 target/release/libvulkan_vrooom.so \
    "$pkgdir"/usr/lib/libvulkan_vrooom.so
  install -Dm644 LICENSE "$pkgdir"/usr/share/licenses/"$pkgname"/LICENSE

  local api_version
  api_version=$(sed -n 's/.*VK_HEADER_VERSION_COMPLETE_STR: &str = "\(.*\)";/\1/p' crates/vrooom-vk/src/generated/dispatch.rs)
  install -d "$pkgdir"/usr/share/vulkan/icd.d
  sed -e "s|@LIBRARY_PATH@|/usr/lib/libvulkan_vrooom.so|g" \
      -e "s|@API_VERSION@|$api_version|g" \
    vrooom_icd.json.in > "$pkgdir"/usr/share/vulkan/icd.d/vrooom_icd.json
  chmod 644 "$pkgdir"/usr/share/vulkan/icd.d/vrooom_icd.json
}
