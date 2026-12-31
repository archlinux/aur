# Maintainer: Ilyas Turki <turki.ilyass at gmail dot com>
pkgname=prayer-times-bin
_pkgname=prayer-times
pkgver=0.5.0
pkgrel=1
pkgdesc="Islamic Prayer Times Information and Notifications"
arch=('x86_64' 'aarch64')
url="https://github.com/ilyasturki/prayer-times"
license=('MIT')
depends=('gcc-libs' 'glibc')
optdepends=('dbus: desktop notifications')
provides=('prayer-times')
conflicts=('prayer-times')
options=('!strip')

source=(
    "LICENSE-${pkgver}::${url}/raw/v${pkgver}/LICENSE"
    "README-${pkgver}.md::${url}/raw/v${pkgver}/README.md"
    "${_pkgname}.bash-${pkgver}::${url}/releases/download/v${pkgver}/prayer-times.bash"
    "_${_pkgname}-${pkgver}::${url}/releases/download/v${pkgver}/_prayer-times"
    "${_pkgname}.fish-${pkgver}::${url}/releases/download/v${pkgver}/prayer-times.fish"
    "${_pkgname}.service-${pkgver}::${url}/raw/v${pkgver}/contrib/${_pkgname}.service"
    "${_pkgname}.png-${pkgver}::${url}/raw/v${pkgver}/assets/mosque-svgrepo-com.png"
)
source_x86_64=("${pkgname}-${pkgver}-x86_64::${url}/releases/download/v${pkgver}/prayer-times-linux-x64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${url}/releases/download/v${pkgver}/prayer-times-linux-arm64")
sha256sums=('868123992bf4c125264aafa1e099480dcb98f7fb792f1d3929453c6d1bfa7757'
            '604545d71e6f64c8445cbeee9684bb47be9ee6aabfbccd5a9f8ce2eb4d3fcd50'
            'c8865854c62b2d4050ec1b83fe926f59e51a35f5b197507c9fc1a11c017a9686'
            'c015ac990ff63871570f91bdf1fc105f1c26371b218430ebb73c6869b97adc13'
            '5d957c628b98dc688675c8a355c97c4d59a998f06a3e79c414ddba7c2078adab'
            '6220cbcf5e4743aa3555bdef964b9e3c9937d0827f6a198baee7183ebf13d92c'
            '673c5c398ab4482e74af5a4d6862b3e1e5243b05de05e30a8d12622104c0a5ad')
sha256sums_x86_64=('446aac2c12f7d2afc3c751b359b2497ee8e049db9a536fc7d3a95d857f0e25b3')
sha256sums_aarch64=('7f09523c7474a39657ed2f96b3aa98fbde2bd3b481e603037eb9e615d4681dcf')

package() {
    install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/${_pkgname}"

    install -Dm644 "${_pkgname}.bash-${pkgver}" \
        "${pkgdir}/usr/share/bash-completion/completions/${_pkgname}"
    install -Dm644 "_${_pkgname}-${pkgver}" \
        "${pkgdir}/usr/share/zsh/site-functions/_${_pkgname}"
    install -Dm644 "${_pkgname}.fish-${pkgver}" \
        "${pkgdir}/usr/share/fish/vendor_completions.d/${_pkgname}.fish"

    install -Dm644 "${_pkgname}.service-${pkgver}" \
        "${pkgdir}/usr/lib/systemd/user/${_pkgname}.service"

    install -Dm644 "${_pkgname}.png-${pkgver}" \
        "${pkgdir}/usr/share/icons/hicolor/128x128/apps/${_pkgname}.png"
    install -Dm644 "LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644 "README-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
