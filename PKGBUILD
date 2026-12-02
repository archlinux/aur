# Maintainer: LIghtJUNction <lightjunction.me@gmail.com>
# SPDX-License-Identifier: 0BSD
pkgname=nvdriver-git
pkgver=0.1.3.ad107.r267.gad6e09f9e6
pkgrel=1
pkgdesc='Experimental Rust NVIDIA kernel modules for the Arch Linux kernel (development snapshot)'
arch=('x86_64')
url='https://github.com/LIghtJUNction/nvdriver'
license=('LicenseRef-Unspecified' 'LicenseRef-NVIDIA-Driver-License-Agreement' 'MIT')
depends=('linux' 'nvidia-580xx-utils=580.196.07')
makedepends=('git' 'linux-headers' 'python' 'rustup' 'kmod' 'zstd')
provides=('nvdriver')
conflicts=('nvdriver' 'NVIDIA-MODULE' 'nvidia' 'nvidia-dkms' 'nvidia-lts' 'nvidia-340xx')
options=('!strip' '!debug')
backup=('etc/mkinitcpio.conf.d/50-nvdriver.conf')
_gsp_version=580.178.04
_nvidia_repo=https://developer.download.nvidia.com/compute/cuda/repos/ubuntu2404/x86_64
_stock_source="nvidia-kernel-source-580-open_${_gsp_version}-1ubuntu1_amd64.deb"
_stock_firmware="nvidia-firmware-580_${_gsp_version}-1ubuntu1_amd64.deb"
source=("nvdriver::git+$url.git#branch=master"
        "$_nvidia_repo/$_stock_source"
        "$_nvidia_repo/$_stock_firmware"
        'nvdriver.modprobe.conf'
        'nvdriver.service'
        '61-nvdriver.rules')
noextract=("$_stock_source" "$_stock_firmware")
sha256sums=('SKIP'
            'c9ee5284527b3e9bcdbfaa3c71e6c5e31c7be12df50ca5ab010527db4b8601a6'
            'b8f0a99f6f1e9f4ff91e1b30f6109509cb72fc2b6ac6cec76e9d050ef98e24b3'
            '1ce6a55da384c7d057d82a239bb1ecf53c9932731f1214cf7a791328f4d73bc5'
            '3dd604ebd212d4d51286bd7525bc6ca5082a84c3aa859ed26e43ed6da8b3ce73'
            '3fb67c7565a250ad5cae23140eb21c76f2a715c0daf932d8b3a67dde5677dbab')

prepare() {
    local staging="$srcdir/r580-firmware"
    local nvidia="$staging/nvidia"
    local fw_archive="./lib/firmware/nvidia/$_gsp_version"
    install -d "$staging" "$nvidia/$_gsp_version"
    ar p "$srcdir/$_stock_source" data.tar.xz |
        bsdtar -xOf - "./usr/src/nvidia-$_gsp_version/nvidia/nv-kernel.o_binary" > "$staging/nv-kernel.o_binary"
    ar p "$srcdir/$_stock_source" data.tar.xz |
        bsdtar -xOf - ./usr/share/doc/nvidia-kernel-source-580-open/copyright > "$staging/BOOT-UCODE-LICENSE"
    ar p "$srcdir/$_stock_firmware" data.tar.xz |
        bsdtar -xOf - ./usr/share/doc/nvidia-firmware-580/copyright > "$staging/NVIDIA-FIRMWARE-LICENSE"
    ar p "$srcdir/$_stock_firmware" data.tar.xz |
        bsdtar -xf - -C "$staging" "$fw_archive/gsp_ga10x.bin" "$fw_archive/gsp_tu10x.bin"
    install -m644 -t "$nvidia/$_gsp_version" "$staging/${fw_archive#./}"/*.bin
    python3 "$srcdir/nvdriver/tools/extract_gsp_boot_ucode.py" \
        --rm-object "$staging/nv-kernel.o_binary" --chip all --out-dir "$nvidia"
}

pkgver() {
    cd nvdriver
    git describe --tags --long --match 'v[0-9]*' --abbrev=10 |
        sed -E 's/^v//;s/-([0-9]+)-g([[:xdigit:]]+)$/\.r\1.g\2/;s/-/./g'
}

build() {
    cd nvdriver
    local output="$srcdir/nvdriver-arch"
    local tag="v$pkgver"
    packaging/arch/build-release.sh "$tag" "$output"
    tar --zstd -xf "$output/nvdriver-$tag-arch-linux-x86_64.tar.zst" -C "$output"
}

package() {
    cd "$srcdir/nvdriver-arch"
    local linux_version
    linux_version=$(sed -n 's/^linux_package_version=//p' kernel-release.txt)
    [[ -n $linux_version ]] || return 1
    depends[0]="linux=$linux_version"
    install -d "$pkgdir/usr"
    cp -R usr/lib "$pkgdir/usr/"
    install -Dm644 etc/mkinitcpio.conf.d/50-nvdriver.conf "$pkgdir/etc/mkinitcpio.conf.d/50-nvdriver.conf"
    install -Dm644 "$srcdir/nvdriver.modprobe.conf" "$pkgdir/usr/lib/modprobe.d/nvdriver.conf"
    install -Dm644 "$srcdir/nvdriver.service" "$pkgdir/usr/lib/systemd/system/nvdriver.service"
    install -d "$pkgdir/usr/lib/systemd/system/multi-user.target.wants"
    ln -s ../nvdriver.service "$pkgdir/usr/lib/systemd/system/multi-user.target.wants/nvdriver.service"

    install -Dm644 "$srcdir/61-nvdriver.rules" "$pkgdir/usr/lib/udev/rules.d/61-nvdriver.rules"

    local firmware_dir="$pkgdir/usr/lib/firmware/updates/nvidia"
    install -d "$firmware_dir"
    cp -R "$srcdir/r580-firmware/nvidia/." "$firmware_dir/"

    install -Dm644 NOTICE.txt "$pkgdir/usr/share/licenses/$pkgname/NOTICE"
    install -Dm644 supported-gpus.txt "$pkgdir/usr/share/licenses/$pkgname/supported-gpus.txt"
    install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" \
        "$srcdir/r580-firmware/BOOT-UCODE-LICENSE" \
        "$srcdir/r580-firmware/NVIDIA-FIRMWARE-LICENSE"
}
