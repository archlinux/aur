# Maintainer: Collide <three-dim-sky@foxmail.com>
# https://github.com/TD-Sky/PKGBUILDs

pkgname=dagtoc-bin
_pkgname=${pkgname%-bin}
pkgver=6.0.0
pkgrel=1
pkgdesc="A CLI tool for operating pdf contents"
arch=('x86_64' 'aarch64')
url="https://github.com/TD-Sky/dagtoc"
license=('MIT')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
source_x86_64=("${pkgname}-x86_64-${pkgver}.zip::$url/releases/download/v${pkgver}/${_pkgname}-x86_64-unknown-linux-musl.zip")
source_aarch64=("${pkgname}-aarch64-${pkgver}.zip::$url/releases/download/v${pkgver}/${_pkgname}-aarch64-unknown-linux-musl.zip")
sha256sums_x86_64=('7e7ac77123503f75576a1c491eaa5405187c3fbcfc9d0f01f427e43fadba4b86')
sha256sums_aarch64=('128df7faccfb19db65fb3c053b09db5b31e016f5d5bf0c2db72e5d06374917cd')
options=(!strip !lto !debug)

package() {
    cd "${_pkgname}-${CARCH}-unknown-linux-musl"

    install -Dm 755 dagtoc -t "${pkgdir}/usr/bin"

    install -Dm 644 completions/_dagtoc -t "${pkgdir}/usr/share/zsh/site-functions"
    install -Dm 644 completions/dagtoc.bash "${pkgdir}/usr/share/bash-completion/completions/dagtoc"
    install -Dm 644 completions/dagtoc.fish -t "${pkgdir}/usr/share/fish/vendor_completions.d"
    install -Dm 644 completions/dagtoc.nu -t "${pkgdir}/usr/share/nushell/vendor/autoload"

    install -Dm 644 LICENSE -t "${pkgdir}/usr/share/licenses/${_pkgname}"
}
