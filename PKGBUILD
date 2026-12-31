pkgname=nekokolpa2
pkgver=3.0.2+619
pkgrel=1
_flutter_version=3.47.2
pkgdesc='Cross-platform eSIM management app for working with local eUICCs, external readers, and remote reader endpoints'
arch=(any)
url='https://github.com/iebb/NekokoLPA2'
license=(MIT)
depends=(gtk3 ccid pcsclite)
options=(!debug)
makedepends=(imagemagick)

if [[ $CARCH == x86_64 ]]; then
    source=("https://github.com/iebb/NekokoLPA2/releases/download/v${pkgver}/ee.nekoko.nlpa2.linux-${pkgver/+/-}-x64.tar.gz")
    sha256sums=('a2d05f54141f57a9a3dadf28155c827b0601a6d2b9bb81858bd7d1d83ea2429b')
else
    source=("https://github.com/iebb/NekokoLPA2/archive/refs/tags/v${pkgver}.tar.gz"
            "git+https://github.com/flutter/flutter.git#tag=${_flutter_version}")
    sha256sums=('e3baba85ae6eb8c091b70a78222f3e252601f31463a3c5db1f1d3d0835f9859f'
                'SKIP')
    makedepends+=(git)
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

build() {
    if [[ $CARCH == x86_64 ]]; then
        export bundledir="${srcdir}"
    else
        cd ${builddir}
        flutter pub get
        flutter build linux --release --dart-define=APP_VARIANT=std --dart-define=GM_PSK_URL="${_GM_PSK_URL}"
        export bundledir=$(printf '%s' ${builddir}/build/linux/*/release/bundle)
    fi
    magick mogrify \
           -resize "128x128" \
           -background none \
           -gravity center \
           -extent "128x128" \
           "${bundledir}/data/flutter_assets/assets/logo.png"
}

package() {
    install -Dm644 "${startdir}/LICENSES/MIT.txt" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm755 "${startdir}/nlpa2.sh" "${pkgdir}/usr/bin/nlpa2"
    install -Dm644 "${startdir}/ee.nekoko.nlpa2.desktop" "${pkgdir}/usr/share/applications/ee.nekoko.nlpa2.desktop"
    install -Dm755 "${bundledir}/nlpa2" "${pkgdir}/usr/share/nlpa2/nlpa2"
    cp -rp "${bundledir}"/{data,lib} "${pkgdir}/usr/share/nlpa2/"
    install -Dm644 "${bundledir}/data/flutter_assets/assets/logo.png" "${pkgdir}/usr/share/icons/hicolor/128x128/apps/ee.nekoko.nlpa2.png"
    install -Dm644 "${bundledir}/data/flutter_assets/assets/logo-community.png" "${pkgdir}/usr/share/icons/hicolor/128x128/apps/ee.nekoko.nlpa2-community.png"

    if [[ $CARCH != x86_64 ]]; then
        trap 'rm -rf -- "${builddir}"' EXIT
    fi
}
