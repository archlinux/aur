# Maintainer: krovyoll <krovyoll@gmail.com>
#
# XMG Control Center - a Linux control center for XMG / Intel LAPQC71 gaming laptops
# (XMG Fusion 15, XMG Neo 15 2019, Eluktronics MAG-15, Aftershock Vapor 15, ...),
# in the spirit of the vendor tools for Windows (and MSI Center / TUXEDO Control Center).
#
# This PKGBUILD builds two packages:
#
#   xmg-control-center  PyQt6 app in the XMG green / black look, in English, German,
#                       Romanian, Russian, Spanish and French:
#                       - Dashboard: CPU / GPU temperatures, load, memory, both fans,
#                         3-minute history, system information, quick switches
#                       - Power and CPU: Silent / Balanced / Performance / Overboost / Custom
#                         profiles, automatic switch on AC / battery, governor, EPP, turbo,
#                         performance limits (power-profiles-daemon aware)
#                       - Fans: automatic, maximum, or a custom curve (full speed from 92 °C)
#                       - Keyboard: per-key RGB on the ITE 8291 controller, 9 hardware effects,
#                         16 animated effects, gradients, saved profiles, Fn and Super lock,
#                         lightbar; the Fn backlight keys and the performance button work
#                       - Battery: health, cycles, charge limit 40-100 %
#                       - Wireless (Wi-Fi, Bluetooth), camera and touchpad on/off (kept
#                         after restart), webcam image controls
#                       - Linux integration: NVIDIA runtime power-off (Turing), PCIe ASPM
#                         policy, read-only check of the BIOS settings that matter for Linux
#                       - BIOS and drivers: firmware and driver status, read-only BIOS backup
#                         (flashrom), UEFI capsule update / rollback through fwupd, log file
#                       Root parts: a pkexec helper (polkit: no password for active wheel
#                       users, BIOS actions always ask) and the xmg-ccd service (restores the
#                       settings at boot and after resume, runs the fan curve and the
#                       keyboard animations, handles the hotkeys).
#                       The ITE 8291 library (ite8291r3-ctl, GPL-2.0) is bundled, pinned.
#
#   qc71-laptop-dkms    The EC platform driver qc71_laptop (github.com/pobrn/qc71_laptop),
#                       pinned, with two patches: builds on Linux 7.x with -Werror, and
#                       reports the performance button as KEY_PERFORMANCE. DKMS builds it
#                       with LLVM=1 for clang-built kernels (CachyOS). Loaded at boot.

pkgbase=xmg-control-center
pkgname=(xmg-control-center qc71-laptop-dkms)
pkgver=1.5.0
pkgrel=1
pkgdesc="Control center for XMG / Intel LAPQC71 laptops: RGB keyboard, power profiles, fans, battery, camera, BIOS"
arch=(any)
url="https://github.com/pobrn/qc71_laptop"
license=(MIT GPL-2.0-only)
makedepends=(python)   # byte-compiles the app (python -m compileall)

# pinned upstream commits (qc71_laptop: 2025-01-06; ite8291r3-ctl: 2026-05-20)
_qc71=ebab4af0b2c5b162bb9f27c80cd284c36b8fb7a9
_qc71ver=0.0.r20250106.g${_qc71::7}.p2       # version of the DKMS module source tree
_ite=4b43277ce0806c11baf1ab601c3e7734ffb2fedf

source=("qc71_laptop-${_qc71}.tar.gz::https://github.com/pobrn/qc71_laptop/archive/${_qc71}.tar.gz"
        "ite8291r3-ctl-${_ite}.tar.gz::https://github.com/pobrn/ite8291r3-ctl/archive/${_ite}.tar.gz"
        0001-fan-check-ec_write_byte-result.patch
        0002-events-report-performance-button.patch
        qc71_laptop.dkms.conf
        qc71_laptop.modules-load.conf
        app.py hw.py kbd.py anim.py i18n.py ctl.py
        helper helper-firmware xmg-ccd
        xmg-control-center.sh
        xmg-ccd.service
        xmg-ccd.sleep
        xmg-control-center.udev.rules
        xmg-control-center.polkit.rules
        com.xmg.controlcenter.policy
        xmg-control-center.desktop
        xmg-control-center.svg
        LICENSE)
sha256sums=('10fbc5427ae060f9b2618913ec688c817a10b818e92567dfb0eb66dc166af0d8'
            '6354b44e43cab92ecda7150deb6b342beea35f9adef69c41be08dec9e6cd86f9'
            'bdb277614b6bfe6ceb11a27099e6fdce6d70ff1ecc72ec083fa8bfda337b9356'
            '134d335ff4f4744ea0ce796c2737b2892d53113aa20cdc33f1017d8c61a73820'
            'a9f5437797ad1990ab1014eb52345768fbd49d7f877a1e90889e21b04d3087a2'
            '7a42ad5a7875b0e9218d38e9bbb302eca78c4964acad89c5a7d188d378fca004'
            'a49126ea3752278f802999b4a70bf23b5db70e0c544ba4892d19aa7f701ad813'
            'ab2968dea3882070c5dad7f479ac1b81ad0f586bef48f947f4d023aa094fc201'
            '8009d29263a97e57c3e22fb5c2a24d2ae38d86fb183ca8d5b228bfbdf5e21b15'
            '2c8bc5d5e8e7f55be57e89e93d9299550839c46b7ec2359eaef42b5015ce7dca'
            '677ba841b94413ca03015413210a8b5e1a4640908ad54e14ad3534dc5e955587'
            '4dbb4360d6b0ca57740eadd029b53a1c41a55f98b5bc6180fb43803516a4f5fa'
            'a443f2136087a50529958c75da9715d70751feefbc82073efa03949c94968b78'
            'edf7d16d4ff590c2eb4d4959c9fb9ee360574b66d3702ec8aa1359fa07d3d2ce'
            'dfe61d66df950da13d21d6506222ac96021c72959178fad0cb86186c8074c27f'
            '7944b9e7110eab0244aa8720999f09e994fe82fd64d36e21d7fa2c3881c11794'
            'e6664212e2684f420abbf8bb6fa5af527faaa6fa6fefbf1dabd94a5b9ed95fb7'
            '1a39973477e319caf43fc6d3b099525af0ddd5177ac3c72975076912d6d17a63'
            'f446820ecb2ed22b8f4bd9ec00b50ce8515de2cda4533bff9a289afd7f573805'
            'ae1089da41fa13f85fdedffab3cc4655f3d58930c31cb05dc964eb71c97ebbe7'
            '6505fc6765a87fab5b4011a3ca35ec2eaa9f794eaf1c708e32bca4fb236174e6'
            '9481234a60282441fba1677c23c079d6f2b8eeda6b5b62a6cba3a831ba25d5bb'
            '45d8a12976b3da35a6f592c1a751db54c91951660772ddc799af252b3f74021e'
            '862a58e5d9d1d2f8aeb4e32c7c2fa482db5ae941e4356b4eae00e982d16f22e5')

prepare() {
    cd "qc71_laptop-${_qc71}"
    patch -Np1 -i "$srcdir/0001-fan-check-ec_write_byte-result.patch"
    patch -Np1 -i "$srcdir/0002-events-report-performance-button.patch"
}

package_xmg-control-center() {
    pkgdesc="Control center for XMG / Intel LAPQC71 laptops: per-key RGB keyboard, power profiles, CPU governor, fan curve, battery charge limit, wireless, camera and touchpad switches, BIOS tools"
    license=(MIT GPL-2.0-only)
    depends=(python python-pyqt6 qt6-svg python-psutil python-pyusb
             polkit systemd networkmanager bluez-utils v4l-utils iw usbutils util-linux psmisc
             qc71-laptop-dkms)
    optdepends=('power-profiles-daemon: power profiles (or tuned-ppd)'
                'fwupd: BIOS capsule updates and rollback, LVFS firmware'
                'flashrom: read-only BIOS backup'
                'msr-tools: Boot Guard status in the BIOS check'
                'konsole: terminal window for system and fwupd updates'
                'kamoso: camera preview')
    install=xmg-control-center.install

    local lib="$pkgdir/usr/lib/xmg-control-center" f
    install -Dm755 xmg-control-center.sh "$pkgdir/usr/bin/xmg-control-center"
    install -Dm755 -t "$lib" app.py helper helper-firmware xmg-ccd
    install -Dm644 -t "$lib" hw.py kbd.py anim.py i18n.py ctl.py
    install -Dm644 -t "$lib/vendor/ite8291r3_ctl" "ite8291r3-ctl-${_ite}"/ite8291r3_ctl/*.py

    install -Dm644 xmg-ccd.service "$pkgdir/usr/lib/systemd/system/xmg-ccd.service"
    install -Dm755 xmg-ccd.sleep "$pkgdir/usr/lib/systemd/system-sleep/xmg-ccd"
    install -Dm644 xmg-control-center.udev.rules "$pkgdir/usr/lib/udev/rules.d/70-xmg-control-center.rules"
    install -Dm644 com.xmg.controlcenter.policy "$pkgdir/usr/share/polkit-1/actions/com.xmg.controlcenter.policy"
    install -Dm644 xmg-control-center.polkit.rules "$pkgdir/usr/share/polkit-1/rules.d/50-xmg-control-center.rules"
    install -Dm644 xmg-control-center.desktop "$pkgdir/usr/share/applications/xmg-control-center.desktop"
    install -Dm644 xmg-control-center.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/xmg-control-center.svg"

    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 "ite8291r3-ctl-${_ite}/LICENSES/GPL-2.0-only.txt" \
        "$pkgdir/usr/share/licenses/$pkgname/ite8291r3-ctl-GPL-2.0-only.txt"

    # byte-code now, so the root helper never writes __pycache__ into /usr at run time
    python -m compileall -q -d /usr/lib/xmg-control-center "$lib"
}

package_qc71-laptop-dkms() {
    pkgdesc="EC platform driver for Intel LAPQC71 laptops (XMG Fusion / Neo 15): fan speeds and control, battery charge limit, Fn / Super lock, lightbar (DKMS, patched for Linux 7.x)"
    license=(GPL-2.0-only)
    depends=(dkms)
    optdepends=('linux-headers: build the module for the linux kernel'
                'linux-cachyos-headers: build the module for the CachyOS kernel')
    provides=(qc71_laptop)
    conflicts=(qc71-laptop-dkms-git qc71_laptop)

    local dest="$pkgdir/usr/src/qc71_laptop-${_qc71ver}"
    cd "qc71_laptop-${_qc71}"
    install -Dm644 -t "$dest" Makefile ./*.c ./*.h
    sed "s/@PKGVER@/${_qc71ver}/" "$srcdir/qc71_laptop.dkms.conf" | install -Dm644 /dev/stdin "$dest/dkms.conf"
    # the module has no device table, so nothing loads it on its own: load it at boot
    install -Dm644 "$srcdir/qc71_laptop.modules-load.conf" "$pkgdir/usr/lib/modules-load.d/qc71_laptop.conf"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
