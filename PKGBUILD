# Maintainer: Mark Collins <tera_1225 hat hotmail ðot com>
# Partially adapted from https://github.com/wasta-linux/lameta-snap

pkgname=lameta
pkgver=3.0.25_beta
pkgrel=1
_upstream_pkgver="${pkgver//_/-}"
_electron=electron39 # this is not what is used by upstream, but rather the nearest one in extra repo
pkgdesc="The Metadata Editor for Transparent Archiving of language document materials"
arch=('any')
url="https://github.com/onset/lameta"
license=('MIT')
options=(!debug !strip) # save time
depends=(
    bash
    "$_electron"
    ffmpeg
    glibc
    libgcc
    nodejs
)
makedepends=(
    yarn
)
source=(
    "${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${_upstream_pkgver}.tar.gz"
    "${pkgname}.desktop"
    'no_node_pin.patch'
    'use_native_ffprobe.patch'
)
sha256sums=('50b63aa84b3417f1fc7464dbea7083fd3647c40ac38c77ecc77bbec9df52ed75'
            '874e1acc986076e9c876c6ccd2efc7ee0dcda322733c018fb8e3d0bf010b8791'
            '172074764c5f824fe385cc2e89cca4c9a8c27405c6bbbf485540110109e43751'
            '8d53ec5af2dea3a3c65f120ed76d68e1dea1d2e6c24d5b4c1c334d1f7ceff77b')

prepare() {
    cd "${srcdir}/${pkgname}-${_upstream_pkgver}"
    echo "Amending .yarnrc.yaml to hide YN0013 (FETCH_NOT_CACHED) warnings" 
    echo -e 'logFilters:\n  - code: "YN0013"\n    level: "discard"' >> .yarnrc.yml
    echo "Applying patch to unpin node version"
    patch --forward --strip=1 --input="${srcdir}/no_node_pin.patch"
    echo "Applying patch to use system ffprobe"
    patch --strip=1 --strip=1 --input="${srcdir}/use_native_ffprobe.patch"
}

build() {
    cd "${srcdir}/${pkgname}-${_upstream_pkgver}"
    yarn install --frozen-lockfile
    yarn build
    yarn strings:compile
    ./node_modules/.bin/electron-builder \
      --linux \
      --x64 \
      --dir \
      --config.electronDist=/usr/lib/"$_electron"
}

package() {
    cd "${srcdir}"
    install -Dm644 "${pkgname}.desktop" -t "${pkgdir}/usr/share/applications/"
    cd "${srcdir}/${pkgname}-${_upstream_pkgver}"
    install -Dm644 "LICENSE" \
   "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 "assets/icon.png" \
            "$pkgdir/usr/share/icons/$pkgname/$pkgname.png"
    install -dm755 "${pkgdir}/var/log/lameta"
    install -d "$pkgdir/usr/lib/$pkgname/"
    ./node_modules/.bin/asar e "release/linux-unpacked/resources/app.asar" "$pkgdir/usr/lib/$pkgname/"
    install -Dm755 /dev/null "${pkgdir}/usr/bin/$pkgname"
    cat >>"${pkgdir}/usr/bin/$pkgname" <<EOD
#! /usr/bin/sh
exec $_electron /usr/lib/$pkgname "\$@"
EOD
    echo "Removing some unnecessary files"
    rm -R "${pkgdir}/usr/lib/lameta/node_modules/flatted/python"
    rm -R "${pkgdir}/usr/lib/lameta/node_modules/flatted/php"

    echo "This build dir is rather large:"
    du -h -d0 "$(dirname "$srcdir/../")"
    echo "Maybe you should consider deleting it"
}
