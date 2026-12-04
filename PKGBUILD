# Maintainer: LIghtJUNction <lightjunction.me@gmail.com>
# SPDX-License-Identifier: 0BSD
pkgname=nvdriver-git
pkgver=0.1.3.ad107.r1106.gd004e45954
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
install=nvdriver.install
backup=('etc/mkinitcpio.conf.d/50-nvdriver.conf')
_gsp_version=580.178.04
_firmware_archive="nvidia-linux-$CARCH-$_gsp_version-firmware.tar.zst"
source=("nvdriver::git+$url.git#branch=master"
        "https://github.com/nvdriver/nvdriver-firmware/releases/download/linux-v$_gsp_version/$_firmware_archive"
        'pack-gsp-runtime.py'
        'nvdriver.modprobe.conf'
        'nvdriver.service'
        '61-nvdriver.rules')
sha256sums=('SKIP'
            '90fb51959d7363dc9f6c9d2944a9a5f1e648b674ccd7b88a1b1649ff3bcc1919'
            'cc984ec1ef92033e0f4807075807ecd382d2606913e4b55a091f902b8de1e74e'
            '30e6120483d3ae8edad13c8f0a578a88f4e203a383831b7d192f92911e3f26ed'
            '3dd604ebd212d4d51286bd7525bc6ca5082a84c3aa859ed26e43ed6da8b3ce73'
            '3fb67c7565a250ad5cae23140eb21c76f2a715c0daf932d8b3a67dde5677dbab')

prepare() {
    PYTHONDONTWRITEBYTECODE=1 python3 "$srcdir/pack-gsp-runtime.py" "$srcdir/nvdriver" \
        "$srcdir/embedded/kernel-open/nvidia/nv-kernel.o_binary" "$srcdir/nvdriver-boot"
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
    cp -R "$srcdir/nvdriver-boot/." "$firmware_dir/"
    install -Dm644 -t "$firmware_dir/$_gsp_version" \
        "$srcdir/files/firmware/gsp_ga10x.bin" "$srcdir/files/firmware/gsp_tu10x.bin"

    if [[ -f "$srcdir/nvdriver/docs/PCIE_LINK_SPEED.md" ]]; then
        install -Dm644 "$srcdir/nvdriver/docs/PCIE_LINK_SPEED.md" "$pkgdir/usr/share/doc/$pkgname/PCIE_LINK_SPEED.md"
    fi
    install -Dm644 NOTICE.txt "$pkgdir/usr/share/licenses/$pkgname/NOTICE"
    install -Dm644 supported-gpus.txt "$pkgdir/usr/share/licenses/$pkgname/supported-gpus.txt"
    install -Dm644 "$srcdir/licenses/LICENSE" \
        "$pkgdir/usr/share/licenses/$pkgname/NVIDIA-FIRMWARE-LICENSE"
}
