# Maintainer: KafCoppelia <k740677208@gmail.com>
# Contributor: jacko <obri.jack.02@gmail.com>

# BUILD INSTRUCTIONS:
# 1. Log in to nxp.com
# 2. Go to https://www.nxp.com/design/design-center/software/development-software/mcuxpresso-software-and-tools-/linkserver-for-microcontrollers:LINKERSERVER
# 3. Click on "Download" and download the current version
# 4. Accept the License terms
# 5. Download the .deb.bin package and place it in the same directory as the PKGBUILD
# 6. Build

pkgname=linkserver
pkgver=26.12.162
pkgrel=1
pkgdesc="A utility for launching and managing GDB servers for NXP debug probes, which also provides a command-line target flash programming capabilities."
arch=('x86_64')
url="https://www.nxp.com/design/design-center/software/development-software/mcuxpresso-software-and-tools-/linkserver-for-microcontrollers:LINKERSERVER"
license=('LicenseRef-linkserver')
depends=('expat' 'libidn2' 'freetype2' 'cairo' 'libjpeg-turbo' 'libgirepository'
        'fontconfig' 'gtk3' 'glibc' 'libusb' 'libproxy' 'librsvg' 'systemd-libs'
        'util-linux-libs' 'zlib' 'dfu-util' 'webkit2gtk-4.1' 'libtiff' 'readline')
makedepends=('patchelf')
_source="LinkServer_${pkgver}.${arch}.deb.bin"
source=("file://${_source}")
sha256sums=('a73689e414147cdec17f650cdf37d5b9044f9ab5706407647d258421ff69d5a6')
options=('!strip' 'staticlibs')

prepare() {
    cd "$srcdir"
    local header_lines
    header_lines=$(LC_ALL=C sed -n 's/^skip="\([0-9][0-9]*\)"$/\1/p; /^skip=/q' "$_source")
    test -n "$header_lines"
    tail -n "+$((header_lines + 1))" "$_source" | bsdtar -xf -

    local deb
    for deb in "LinkServer_$pkgver.$CARCH" MCU-Link LPCScrypt; do
        mkdir "$deb"
        bsdtar -xf "$deb.deb" -C "$deb" data.tar.gz
        bsdtar -xf "$deb/data.tar.gz" -C "$deb"
    done
}


package() {
    cd "$srcdir"
    local main="LinkServer_$pkgver.$CARCH"
    local app="/usr/lib/$pkgname"
    install -d "$pkgdir/usr/lib" "$pkgdir/opt"
    cp -a "$main/usr/local/LinkServer_$pkgver" "$pkgdir$app"
    cp -a MCU-Link/usr/local/MCU-LINK_installer_* "$pkgdir$app/MCU-LINK"
    cp -a LPCScrypt/usr/local/lpcscrypt-* "$pkgdir$app/lpcscrypt"
    ln -s "../usr/lib/$pkgname" "$pkgdir/opt/$pkgname"

    cp -a "$main/usr/share" "$pkgdir/usr/"
    sed -i "s|/usr/local/LinkServer_$pkgver|$app|g" "$pkgdir/usr/share/applications/com.nxp.linkserver-$pkgver.desktop"
    patchelf --set-rpath '$ORIGIN' "$pkgdir$app/binaries/crt_emu_cm_redlink"
    local runtime="$pkgdir$app/dist/_internal"
    patchelf --set-rpath '$ORIGIN' "$runtime/libbsd.so.0" "$runtime/libssl.so.3" "$runtime/libtk8.6.so"
    local extension
    for extension in _tkinter _ssl _hashlib; do
        patchelf --set-rpath '$ORIGIN/../..' "$runtime"/python*/lib-dynload/"$extension".*.so
    done
    # The TIFF loader uses LIBTIFF_4.0; Arch's libtiff supplies it with the native JPEG ABI.
    rm "$runtime/libtiff.so.6"
    # The bundled readline cannot satisfy Arch executables launched by the frozen app.
    rm "$runtime/libreadline.so.8"

    cp -a "$main/lib/udev" "$pkgdir/usr/lib/"
    cp -a MCU-Link/lib/udev "$pkgdir/usr/lib/"
    cp -a LPCScrypt/lib/udev "$pkgdir/usr/lib/"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
