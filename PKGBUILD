# Maintainer: LIghtJUNction <lightjunction.me@gmail.com>
# SPDX-License-Identifier: 0BSD
pkgname=nvdriver-git
pkgver=0.1.3.ad107.r87.g132b7b7541
pkgrel=1
pkgdesc='Experimental Rust NVIDIA kernel modules for the Arch Linux kernel (development snapshot)'
arch=('x86_64')
url='https://github.com/LIghtJUNction/nvdriver'
license=('LicenseRef-Unspecified' 'LicenseRef-NVIDIA-Driver-License-Agreement' 'MIT')
depends=('linux' 'nvidia-utils=620.73.04')
makedepends=('git' 'linux-headers' 'python' 'rustup' 'kmod' 'zstd')
provides=('nvdriver')
conflicts=('nvdriver' 'NVIDIA-MODULE' 'nvidia' 'nvidia-dkms' 'nvidia-lts' 'nvidia-340xx')
options=('!strip' '!debug')
backup=('etc/mkinitcpio.conf.d/50-nvdriver.conf')
_gsp_version=620.70.06
_gsp_archive="nvdriver-gsp-$_gsp_version.tar.zst"
_ucodes_archive="nvdriver-ucodes-$_gsp_version.tar.zst"
_ada_boot_archive="nvdriver-ada-boot-$_gsp_version.tar.zst"
_ada_scrubber_archive="nvdriver-ada-scrubber-$_gsp_version.tar.zst"
source=("nvdriver::git+$url.git#branch=master"
        "https://github.com/LIghtJUNction/nvdriver-firmware/releases/download/v$_gsp_version/$_gsp_archive"
        "https://github.com/LIghtJUNction/nvdriver-firmware/releases/download/v$_gsp_version/$_ucodes_archive"
        "https://github.com/LIghtJUNction/nvdriver-firmware/releases/download/v$_gsp_version-ada-boot/$_ada_boot_archive"
        "https://github.com/LIghtJUNction/nvdriver-firmware/releases/download/v$_gsp_version-ada-scrubber/$_ada_scrubber_archive"
        'nvdriver.modprobe.conf'
        'nvdriver.service'
        '61-nvdriver.rules')
noextract=("$_gsp_archive" "$_ucodes_archive" "$_ada_boot_archive" "$_ada_scrubber_archive")
sha256sums=('SKIP'
            'fb24dee2f0ecd9515df054975d7409660b123b7db202fdde6bf72d282506132f'
            '95baab9dfc36f753067013bf867865605347cf996ddb561d42577681c3420ffd'
            '70ae095a14ace35d04cc43b180065fe3631bad2712f07601055428b963e98abd'
            'a8f31aee9d3b6883dba4c51a390d436da85896a7afdab50765df782d04ac5f44'
            'c233a70ab36550a1f3e0c6ac2dbafc1cc4157ec91c34623c7ed00ef0bf08b2e6'
            '3dd604ebd212d4d51286bd7525bc6ca5082a84c3aa859ed26e43ed6da8b3ce73'
            '3fb67c7565a250ad5cae23140eb21c76f2a715c0daf932d8b3a67dde5677dbab')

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

    local firmware_dir="$pkgdir/usr/lib/firmware/updates/nvidia/$_gsp_version"
    install -d "$firmware_dir"
    bsdtar -xf "$srcdir/$_gsp_archive" -C "$firmware_dir" gsp_ga10x.bin gsp_tu10x.bin
    bsdtar -xf "$srcdir/$_ucodes_archive" -C "$firmware_dir" ucodes_ga10x.bin ucodes_tu10x.bin
    bsdtar -xf "$srcdir/$_ada_boot_archive" -C "$firmware_dir" \
        ./gsp_ad102_boot.bin ./gsp_ad102_boot.desc \
        ./gsp_ad102_sec2_load.bin ./gsp_ad102_sec2_load.desc ./gsp_ad102_sec2_load.sig \
        ./gsp_ad102_sec2_unload.bin ./gsp_ad102_sec2_unload.desc ./gsp_ad102_sec2_unload.sig
    bsdtar -xf "$srcdir/$_ada_scrubber_archive" -C "$firmware_dir" \
        gsp_ad102_sec2_scrub.bin gsp_ad102_sec2_scrub.desc gsp_ad102_sec2_scrub.sig

    install -Dm644 NOTICE.txt "$pkgdir/usr/share/licenses/$pkgname/NOTICE"
    install -Dm644 supported-gpus.txt "$pkgdir/usr/share/licenses/$pkgname/supported-gpus.txt"
    bsdtar -xOf "$srcdir/$_gsp_archive" NVIDIA-FIRMWARE-LICENSE > "$pkgdir/usr/share/licenses/$pkgname/NVIDIA-FIRMWARE-LICENSE"
    [[ -s "$pkgdir/usr/share/licenses/$pkgname/NVIDIA-FIRMWARE-LICENSE" ]] || return 1
    bsdtar -xOf "$srcdir/$_ucodes_archive" NVIDIA-FIRMWARE-LICENSE > "$pkgdir/usr/share/licenses/$pkgname/NVIDIA-UCODES-LICENSE"
    [[ -s "$pkgdir/usr/share/licenses/$pkgname/NVIDIA-UCODES-LICENSE" ]] || return 1
    bsdtar -xOf "$srcdir/$_ada_boot_archive" ./NVIDIA-ADA-BOOT-LICENSE > "$pkgdir/usr/share/licenses/$pkgname/NVIDIA-ADA-BOOT-LICENSE"
    [[ -s "$pkgdir/usr/share/licenses/$pkgname/NVIDIA-ADA-BOOT-LICENSE" ]] || return 1
    bsdtar -xOf "$srcdir/$_ada_scrubber_archive" NVIDIA-ADA-SCRUBBER-LICENSE > "$pkgdir/usr/share/licenses/$pkgname/NVIDIA-ADA-SCRUBBER-LICENSE"
    [[ -s "$pkgdir/usr/share/licenses/$pkgname/NVIDIA-ADA-SCRUBBER-LICENSE" ]]
}
