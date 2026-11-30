# Maintainer: LIghtJUNction <lightjunction.me@gmail.com>
# SPDX-License-Identifier: 0BSD
pkgname=nvdriver-git
pkgver=0.1.0.r39.gc54b529053
pkgrel=1
pkgdesc='Experimental Rust NVIDIA kernel modules for the Arch Linux kernel (development snapshot)'
arch=('x86_64')
url='https://github.com/QuixiAI/nvdriver'
license=('LicenseRef-Unspecified')
depends=('linux')
makedepends=('git' 'linux-headers' 'python' 'rustup' 'kmod' 'zstd')
provides=('nvdriver')
conflicts=('nvdriver')
options=('!strip' '!debug')
source=("nvdriver::git+$url.git" 'arch-linux-compat.patch')
sha256sums=('SKIP' 'add26c8ecda1ace6f96e18a9bbd8bf30b5e28e4d722f5161a0524655017e05aa')

pkgver() {
    cd nvdriver
    git describe --tags --long --match 'v[0-9]*' --abbrev=10 |
        sed -E 's/^v//;s/-([0-9]+)-g([[:xdigit:]]+)$/\.r\1.g\2/;s/-/./g'
}

prepare() {
    cd nvdriver
    if ! git apply --reverse --check "$srcdir/arch-linux-compat.patch" 2>/dev/null; then
        git apply "$srcdir/arch-linux-compat.patch"
    fi
}

build() {
    cd nvdriver
    local headers kernel_pkgver files kernel_build rustc
    headers=$(pacman -Q linux-headers)
    kernel_pkgver=${headers#linux-headers }
    if [[ $(pacman -Q linux) != "linux $kernel_pkgver" ]]; then
        error 'The linux and linux-headers package versions must match.'
        return 1
    fi
    files=$(pacman -Qlq linux-headers)
    kernel_build=$(awk '/^\/usr\/lib\/modules\/[^/]+\/build\/$/ { sub(/\/$/, ""); print }' <<< "$files")
    [[ -d $kernel_build ]] || return 1
    rustc=$(rustup which rustc)
    make -C src/nvidia clean
    make VGX_BUILD= VGX_KVM_BUILD= VGX_DEVICE_VM_BUILD= KERNEL_SOURCES="$kernel_build" RUSTC="$rustc" \
        CONFIG_DEBUG_INFO_BTF_MODULES= modules
}

package() {
    cd nvdriver
    local installed_linux files kernel_build kernel_release
    installed_linux=$(pacman -Q linux)
    depends[0]="linux=${installed_linux#linux }"
    files=$(pacman -Qlq linux-headers)
    kernel_build=$(awk '/^\/usr\/lib\/modules\/[^/]+\/build\/$/ { sub(/\/$/, ""); print }' <<< "$files")
    kernel_release=${kernel_build%/build}
    kernel_release=${kernel_release##*/}
    local module module_dir="$pkgdir/usr/lib/modules/$kernel_release/extramodules"
    install -d "$module_dir"
    for module in nvidia_rs nvidia_rs_modeset nvidia_rs_drm nvidia_rs_peermem; do
        zstd -q -f "kernel-open/$module.ko" -o "$module_dir/$module.ko.zst" || return 1
    done
    install -Dm644 NOTICE.txt "$pkgdir/usr/share/licenses/$pkgname/NOTICE"
    install -Dm644 licenses/supported-gpus.txt "$pkgdir/usr/share/licenses/$pkgname/supported-gpus.txt"
}
