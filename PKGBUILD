_name=webcord
pkgname=${_name}-bin
pkgver=5.0.3
pkgrel=1
pkgdesc='A Discord client implemented directly without Discord API (binary release)'
arch=('x86_64' 'aarch64')
url="https://github.com/SpacingBat3/WebCord"
license=('MIT')
provides=("${_name}")
conflicts=("${_name}")
options=('!strip' '!emptydirs')

depends=(
    'alsa-lib'
    'at-spi2-core'
    'bash'
    'cairo'
    'dbus'
    'expat'
    'glib2'
    'glibc'
    'gtk3'
    'libcups'
    'libgcc'
    'libx11'
    'libxcb'
    'libxcomposite'
    'libxdamage'
    'libxext'
    'libxfixes'
    'libxkbcommon'
    'libxrandr'
    'mesa'
    'nspr'
    'nss'
    'pango'
    'systemd-libs'
)

_get_source() {
    echo -n "${url}/releases/download/v${pkgver}/${_name}_${pkgver}_${1}.deb"
}

source=('flags.sh')
source_x86_64=("$(_get_source amd64)")
source_aarch64=("$(_get_source arm64)")

sha256sums=('d83693ffd8034c21030262ac00ce529c8da7b0196ea4b4eb2168861fc2657a2a')
sha256sums_x86_64=('9a1f17557487574a1b53dc5a1a8af0be4f30db63f8e32143d99386a757aa5060')
sha256sums_aarch64=('42839f3248bf6038c88e91c6b2004113c22290acb8e69bfa5926e8c35f8e78c8')

package() {
    bsdtar -xf 'data.tar.xz' \
        -C "${pkgdir}" \
        --exclude="usr/lib/.build-id" \
        --exclude="usr/bin" \
        --exclude="usr/share/doc"

    mv "${pkgdir}/usr/lib" "${pkgdir}/opt"

    sed -e "s|@NAME@|${_name}|;s|@EXEC@|/opt/${_name}/${_name}|" "${source[0]}" |
        install -Dm755 '/dev/stdin' "${pkgdir}/usr/bin/${_name}"
}
