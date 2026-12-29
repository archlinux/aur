pkgname=flipflip-bin
pkgver=5.3.0
pkgrel=1
pkgdesc="The latest pre-compiled package from the official GitHub page - a glorified slideshow, with lots of bells and whistles"
url="https://github.com/regtemp8/flipflip"
arch=('x86_64')
makedepends=('wget' 'unzip')
license=('MIT')
source=("flipflip.sh" "flipflip.desktop" 
        "FlipFlip-Linux.zip::https://github.com/regtemp8/flipflip/releases/download/v${pkgver}/FlipFlip-Linux-x64-${pkgver}.zip")
sha256sums=('b21b92049418ac57a1283bd775e914460ea759ec00ef51ef3456a29b8231babf'
            'a8b776757171dc59876c9f0e938328beff3ab7c8f12dc38cde8caa063ddc3038'
            '78117cfcafd43bb2f1921e5589a3563e3718e756186fc4cd8d4bf235f5c5e772')

package() {
    # extract zip file
    unzip FlipFlip-Linux.zip

    # install license
    cd "${srcdir}/FlipFlip-linux-x64"
    install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"

    # move package into its resting place
    cd ${srcdir}
    cp -r FlipFlip-linux-x64 $pkgdir/usr/share/flipflip
    rm -fr FlipFlip-linux-x64

    # fix permissions
    chmod 755 $pkgdir/usr/share/flipflip

    # install .desktop file and bash launch script
    install -Dm644 "flipflip.desktop" "$pkgdir/usr/share/applications/flipflip.desktop"
    install -Dm755 "flipflip.sh" "$pkgdir/usr/bin/flipflip"
}
