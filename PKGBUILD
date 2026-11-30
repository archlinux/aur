# Maintainer: LIghtJUNction <lightjunction.me@gmail.com>
# SPDX-License-Identifier: 0BSD
pkgname=nvdriver-git
pkgver=0.1.0.r43.g7c7ee181af
pkgrel=3
pkgdesc='Experimental Rust NVIDIA kernel modules for the Arch Linux kernel (development snapshot)'
arch=('x86_64')
url='https://github.com/LIghtJUNction/nvdriver'
license=('LicenseRef-Unspecified' 'LicenseRef-NVIDIA-Driver-License-Agreement')
depends=('linux' 'nvidia-utils')
makedepends=('git' 'linux-headers' 'python' 'rustup' 'kmod' 'zstd')
provides=('nvdriver')
conflicts=('nvdriver' 'NVIDIA-MODULE' 'nvidia' 'nvidia-dkms' 'nvidia-lts' 'nvidia-340xx')
options=('!strip' '!debug')
backup=('etc/mkinitcpio.conf.d/50-nvdriver.conf')
_gsp_version=620.70.06
_gsp_package="nvidia-utils-$_gsp_version-1-x86_64.pkg.tar.zst"
source=("nvdriver::git+$url.git"
        "https://archive.archlinux.org/packages/n/nvidia-utils/$_gsp_package"
        'nvdriver.modprobe.conf'
        'nvdriver.service'
        '61-nvdriver.rules')
noextract=("$_gsp_package")
sha256sums=('SKIP'
            '069ed87a6b3548b2903765208e68290db0b2af04f81a256c63eb3f46d91ff04a'
            'b3d44f8212d0090f68a5436cb64fb75174e06e483b596a6e965561490d0b4391'
            '3dd604ebd212d4d51286bd7525bc6ca5082a84c3aa859ed26e43ed6da8b3ce73'
            '41db5512f66bcf645cb2a9db8a09579e3c77b89d325db92867661690e8f0f162')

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

    local firmware_source="usr/lib/firmware/nvidia/$_gsp_version"
    local firmware_dir="$pkgdir/usr/lib/firmware/updates/nvidia/$_gsp_version"
    local firmware
    install -d "$firmware_dir"
    for firmware in gsp_ga10x.bin gsp_tu10x.bin; do
        bsdtar -xOf "$srcdir/$_gsp_package" "$firmware_source/$firmware" > "$firmware_dir/$firmware"
        [[ -s "$firmware_dir/$firmware" ]] || return 1
    done

    install -Dm644 NOTICE.txt "$pkgdir/usr/share/licenses/$pkgname/NOTICE"
    install -Dm644 supported-gpus.txt "$pkgdir/usr/share/licenses/$pkgname/supported-gpus.txt"
    bsdtar -xOf "$srcdir/$_gsp_package" usr/share/licenses/nvidia-utils/LICENSE > "$pkgdir/usr/share/licenses/$pkgname/NVIDIA-FIRMWARE-LICENSE"
    [[ -s "$pkgdir/usr/share/licenses/$pkgname/NVIDIA-FIRMWARE-LICENSE" ]]
}
