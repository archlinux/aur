# Maintainer: Anty0 <anty150 at gmail dot com>


# Helper variables for updaurpkg (https://aur.archlinux.org/packages/updaurpkg-git)
_upstreamver='v1.3.1'
_upstreamver_regex='^v[0-9]+\.[0-9]+\.[0-9]+$'
_source_type='github-tags'
_repo='AstroDogeDX/CVRX'

pkgname='cvrx'
_pkgname='CVRX'
pkgver="${_upstreamver#v}"
pkgrel=1
pkgdesc="A standalone companion app for ChilloutVR that expands the user experience!"
url="https://github.com/${_repo}"
depends=(
    'alsa-lib'
    'at-spi2-core'
    'cairo'
    'dbus'
    'expat'
    'glib2'
    'glibc'
    'gtk3'
    'libcups'
    'libgcc'
    'libnotify'
    'libx11'
    'libxcb'
    'libxcomposite'
    'libxdamage'
    'libxext'
    'libxfixes'
    'libxkbcommon'
    'libxrandr'
    'libxss'
    'libxtst'
    'mesa'
    'nspr'
    'nss'
    'pango'
    'systemd-libs'
    'xdg-utils'
)
makedepends=(
    'npm'
    'unzip'
    'zip'
)
license=('MIT AND Apache-2.0')
arch=('x86_64')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/${_upstreamver}.tar.gz" "only-linux.patch" "cvrx.desktop")
sha256sums=('57679081e484808cd1bc93670787aef12d586302dcf846a8692e7d45fa333ab9'
            'a50972522ddc85fa4d86c639939547b008c84ca294cc7a16244249f2a2036528'
            'cbf5f1c452810bd4c2f88de6785ff0cacc4030edb91fe33e08fa30086ea682dd')

prepare() {
    cd "${srcdir}/${_pkgname}-${pkgver}/"
    patch -Np1 -i "${srcdir}/only-linux.patch"
    npm pkg set 'overrides.yauzl=3.4.0'
    npm_config_allow_git=all electron_config_cache="${srcdir}/electron-cache" \
        npm install --cache "${srcdir}/npm-cache"
}

build() {
    cd "${srcdir}/${_pkgname}-${pkgver}/"
    npm_config_cache="${srcdir}/npm-cache" electron_config_cache="${srcdir}/electron-cache" \
        npm run make
}

package() {
    cd "${srcdir}/${_pkgname}-${pkgver}/"
    unzip "out/make/zip/linux/x64/${_pkgname}-linux-x64-${pkgver}.zip" -d "${pkgdir}/opt"
    chmod 755 "${pkgdir}/opt/${_pkgname}-linux-x64"

    mkdir -p "${pkgdir}/usr/bin"
    ln -s "/opt/${_pkgname}-linux-x64/cvrx" "${pkgdir}/usr/bin/cvrx"

    install -Dm644 "${srcdir}/cvrx.desktop" "${pkgdir}/usr/share/applications/cvrx.desktop"
    install -Dm644 icon/cvrx-logo.png "${pkgdir}/usr/share/pixmaps/cvrx.png"
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
