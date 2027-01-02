pkgname=nekokolpa2
pkgver=3.0.3+620
pkgrel=2
_flutter_version=3.47.2
pkgdesc='Cross-platform eSIM management app for working with local eUICCs, external readers, and remote reader endpoints'
arch=(any)
url='https://github.com/iebb/NekokoLPA2'
license=(MIT)
depends=(gtk3 ccid pcsclite)
options=(!debug)
makedepends=(imagemagick)

source=('https://raw.githubusercontent.com/iebb/NekokoLPA2/0fdb49d04ca846e930b99f7b5c9d2d012e22baec/ohos/AppScope/resources/base/media/app_icon.png')
sha256sums=('11e9d42969ddc4505ead19502ba7f8689b559a3bac270453fe558fdf1b881bba')

if [[ $CARCH == x86_64 ]]; then
    source+=("https://github.com/iebb/NekokoLPA2/releases/download/v${pkgver}/ee.nekoko.nlpa2.linux-${pkgver/+/-}-x64.tar.gz")
    sha256sums+=('0711679659eca417001d885f8fc054da55db53b1a295a410f15b7444ea13469a')
else
    source+=("https://github.com/iebb/NekokoLPA2/archive/refs/tags/v${pkgver}.tar.gz"
            "https://storage.googleapis.com/flutter_infra_release/releases/stable/linux/flutter_linux_${_flutter_version}-stable.tar.xz")
    sha256sums+=('88e345f1178f65a27a542f7878ee0d819889affd4c9067150325fc08c39609e5'
                 '447878859d01ca9bfdb99a85f245af07ed8a15fedcd9d189c4749e8e92d1f185')
fi

_GM_PSK_URL='https://key.9esim.com/psk'

prepare() {
    if [[ $CARCH == x86_64 ]]; then
        return 0
    fi
    # suppressing -> WARNING: Package contains a reference to $srcdir
    export builddir="$(mktemp -d "/tmp/${pkgname}.XXXXXXXX")"
    cp -a "${srcdir}/NekokoLPA2-${pkgver/+/-}/." "${builddir}/"

    export PATH="${srcdir}/flutter/bin:$PATH"
    flutter doctor # init??
}

_icon_sizes=(16 24 32 48 64 128 256 512 1024)

build() {
    if [[ $CARCH == x86_64 ]]; then
        export bundledir="${srcdir}"
    else
        cd ${builddir}
        flutter pub get
        flutter build linux --release --dart-define=APP_VARIANT=std --dart-define=GM_PSK_URL="${_GM_PSK_URL}"
        export bundledir=$(printf '%s' ${builddir}/build/linux/*/release/bundle)
    fi

    export iconsdir="${bundledir}/icons/hicolor"
    mkdir -p ${iconsdir}

    magick "${startdir}/app_icon.png" -alpha off -fuzz 20% -fill black \
           -draw "color 0,0 floodfill" -threshold 0 "${iconsdir}/mask.png"
    magick mogrify -morphology Erode Diamond:1 "${iconsdir}/mask.png"
    for size in "${_icon_sizes[@]}"; do
        magick "${startdir}/app_icon.png" "${iconsdir}/mask.png" \
               -alpha off \
               -compose CopyOpacity -composite \
               -resize "${size}x${size}" \
               "${iconsdir}/${size}x${size}.png"
    done
    rm "${iconsdir}/mask.png"
}

package() {
    install -Dm644 "${startdir}/LICENSES/MIT.txt" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm755 "${startdir}/nlpa2.sh" "${pkgdir}/usr/bin/nlpa2"
    install -Dm644 "${startdir}/ee.nekoko.nlpa2.desktop" "${pkgdir}/usr/share/applications/ee.nekoko.nlpa2.desktop"
    install -Dm755 "${bundledir}/nlpa2" "${pkgdir}/usr/share/nlpa2/nlpa2"
    cp -rp "${bundledir}"/{data,lib} "${pkgdir}/usr/share/nlpa2/"
    install -Dm644 "${bundledir}/data/flutter_assets/assets/logo-community.png" "${pkgdir}/usr/share/icons/hicolor/128x128/apps/ee.nekoko.nlpa2-community.png"
    for size in "${_icon_sizes[@]}"; do
        install -Dm644 "${iconsdir}/${size}x${size}.png" \
                "${pkgdir}/usr/share/icons/hicolor/${size}x${size}/apps/ee.nekoko.nlpa2.png"
    done

    if [[ $CARCH != x86_64 ]]; then
        trap 'rm -rf -- "${builddir}"' EXIT
    fi
}
