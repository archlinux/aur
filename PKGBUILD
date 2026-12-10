# Maintainer: Joshua Su <i@joshua.su>
# Adapted from the upstream Arch recipe at v1.1.0.
# SPDX-License-Identifier: GPL-2.0-or-later
# SPDX-FileCopyrightText: 2026 the Linux-on-Honor-Magicbook-14-Pro contributors

pkgname=honor-fmbp-edid
pkgver=1.1.0
pkgrel=1
pkgdesc='Patched EDID for HDR on the HONOR MagicBook Pro 14 (FMB-P) internal panel'
arch=('any')
url='https://github.com/colorcube/Linux-on-Honor-Magicbook-14-Pro'
license=('LicenseRef-OEM-firmware-derived' 'CC-BY-4.0' 'GPL-2.0-or-later')
optdepends=('grub: automatically configure the EDID override for standard GRUB setups'
            'mkinitcpio: include the EDID in the initramfs')
install=$pkgname.install
source=("honor-fmbp-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
b2sums=('bc9defa24286debdf4780edfc04953c6addc2a3b5fc2d04daecaa01a650c28115d6e2589cd6b592bb1e980ef2097cb88457d692deac53dc52ee1bc01d0905341')

package() {
    cd "$srcdir/Linux-on-Honor-Magicbook-14-Pro-$pkgver" || return 1

    install -Dm644 fixes/edid/edp-hdr.bin "$pkgdir/usr/lib/firmware/edid/honor-fmbp/edp-hdr.bin"
    install -Dm644 fixes/edid/mkinitcpio-honor-fmbp-edid.conf "$pkgdir/etc/mkinitcpio.conf.d/50-honor-fmbp-edid.conf"
    install -Dm644 fixes/edid/grub-honor-fmbp-edid.cfg "$pkgdir/etc/default/grub.d/50-honor-fmbp-edid.cfg"
    install -Dm644 fixes/edid/README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
    install -Dm644 LICENSES/LicenseRef-OEM-firmware-derived.txt "$pkgdir/usr/share/licenses/$pkgname/LicenseRef-OEM-firmware-derived.txt"
}
