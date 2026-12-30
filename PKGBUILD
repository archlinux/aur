pkgname=nekokolpa2
pkgver=3.0.0
pkgrel=615
_flutter_version=3.47.2
pkgdesc='Cross-platform eSIM management app for working with local eUICCs, external readers, and remote reader endpoints'
arch=(any)
url='https://github.com/iebb/NekokoLPA2'
license=(MIT)
depends=(gtk3 ccid pcsclite)
options=(!debug)
makedepends=(imagemagick)

if [[ $(uname -m) == x86_64 ]]; then
    source=("https://github.com/iebb/NekokoLPA2/releases/download/v${pkgver}%2B${pkgrel}/ee.nekoko.nlpa2.linux-${pkgver}-${pkgrel}-x64.tar.gz")
    sha256sums=('f2bd7cc2cc943f05570b653acd1dce280c191a4d6dbaa7bad65618a86cd24033')
else
    source=("https://github.com//iebb/NekokoLPA2/archive/refs/tags/v${pkgver}+${pkgrel}.tar.gz"
            "git+https://github.com/flutter/flutter.git#tag=${_flutter_version}")
    sha256sums=('db23a2441c06e9f4bb8376ce1b5160fd589e857ea4e960f33633fc786b7e112c'
                'SKIP')
    makedepends+=(git)
fi

_GM_PSK_URL='https://key.9esim.com/psk'

prepare() {
    if [[ $(uname -m) == x86_64 ]]; then
        return 0
    fi
    # suppressing -> WARNING: Package contains a reference to $srcdir
    export builddir="$(mktemp -d "/tmp/${pkgname}.XXXXXXXX")"
    cp -a "${srcdir}/NekokoLPA2-${pkgver}-${pkgrel}/." "${builddir}/"

    export PATH="${srcdir}/flutter/bin:$PATH"
    flutter doctor # init??
}

build() {
    if [[ $(uname -m) == x86_64 ]]; then
        return 0
    fi
    cd ${builddir}
    flutter pub get
    flutter build linux --release --dart-define=APP_VARIANT=std --dart-define=GM_PSK_URL="${_GM_PSK_URL}"
}

package() {
    if [[ $(uname -m) == x86_64 ]]; then
        bundledir="${srcdir}"
    else
        bundledir=$(printf '%s' ${builddir}/build/linux/*/release/bundle)
    fi

    install -Dm644 "${startdir}/LICENSES/MIT.txt" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm755 "${startdir}/nlpa2.sh" "${pkgdir}/usr/bin/nlpa2"
    install -Dm644 "${startdir}/ee.nekoko.nlpa2.desktop" "${pkgdir}/usr/share/applications/ee.nekoko.nlpa2.desktop"
    install -Dm755 "${bundledir}/nlpa2" "${pkgdir}/usr/share/nlpa2/nlpa2"
    cp -rp "${bundledir}"/{data,lib} "${pkgdir}/usr/share/nlpa2/"
    magick mogrify \
           -resize "128x128" \
           -background none \
           -gravity center \
           -extent "128x128" \
           "${bundledir}/data/flutter_assets/assets/logo.png"
    install -Dm644 "${bundledir}/data/flutter_assets/assets/logo.png" "${pkgdir}/usr/share/icons/hicolor/128x128/apps/ee.nekoko.nlpa2.png"
    install -Dm644 "${bundledir}/data/flutter_assets/assets/logo-community.png" "${pkgdir}/usr/share/icons/hicolor/128x128/apps/ee.nekoko.nlpa2-community.png"

    if [[ $(uname -m) != x86_64 ]]; then
        trap 'rm -rf -- "$builddir"' EXIT
    fi
}
