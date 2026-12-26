# Maintainer: Yaroslav Bychkov <by3kov8roslav@gmail.com>
pkgname=es8336-huawei-nbm-wxx9-dkms
_pkgname=${pkgname%-dkms}
pkgver=1.0
pkgrel=2
pkgdesc="AMD ACP + ES8336 audio drivers with DMI/GPIO fixes for Huawei MateBook NBM-WXX9 (M1020), DKMS build"
arch=('any')
url="https://aur.archlinux.org/packages/$pkgname"
license=('GPL-2.0-only OR BSD-3-Clause' 'GPL-2.0-or-later')
depends=('dkms')
optdepends=('linux-headers: build modules for the Arch linux kernel')
source=("$_pkgname-$pkgver.tar.gz")
sha256sums=('6d1b5c2b43e2a7fe9fabb8e1d6d5c762f4a9f7790b76383de56a392ad1608bc1')

package() {
    local srcroot="$srcdir/$_pkgname-$pkgver"
    local modroot="$pkgdir/usr/src/$_pkgname-$pkgver"
    install -dm755 "$modroot"
    cp -a "$srcroot"/. "$modroot/"

    cat > "$modroot/dkms.conf" <<DKMSCONF
PACKAGE_NAME="$_pkgname"
PACKAGE_VERSION="$pkgver"

MAKE[0]="make -C \${kernel_source_dir} M=\${dkms_tree}/$_pkgname/$pkgver/build modules"
MAKE[1]="make -C \${kernel_source_dir} M=\${dkms_tree}/$_pkgname/$pkgver/build modules"
CLEAN="make -C \${kernel_source_dir} M=\${dkms_tree}/$_pkgname/$pkgver/build clean"

BUILT_MODULE_NAME[0]="snd-acp-config"
BUILT_MODULE_LOCATION[0]="./"
DEST_MODULE_LOCATION[0]="/updates/dkms"

BUILT_MODULE_NAME[1]="snd-acp-legacy-mach"
BUILT_MODULE_LOCATION[1]="./"
DEST_MODULE_LOCATION[1]="/updates/dkms"

AUTOINSTALL="yes"
DKMSCONF
    chmod 644 "$modroot/dkms.conf"

    install -Dm644 "$srcroot/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 "$srcroot/README.md" "$pkgdir/usr/share/doc/$pkgname/README.md"

    install -Dm644 "$srcroot/ucm/master.conf" \
        "$pkgdir/usr/share/alsa/ucm2/conf.d/acp3x-es83xx/HUAWEI-NBM_WXX9-M1020-NBM_WXX9_PCB_B2.conf"
    install -Dm644 "$srcroot/ucm/verb-hifi.conf" \
        "$pkgdir/usr/share/alsa/ucm2/AMD/acp3x-es83xx/HiFi-nbm-wxx9-m1020.conf"
}
