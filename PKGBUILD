# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_pkgauthor=Squirreljetpack
_pkgname=cyst
_execname=${_pkgname}
_archive_preffix=matchmaker
pkgname=${_pkgname}-bin
pkgdesc="systemd TUI and CLI"

pkgver=0.2.2
pkgrel=1
_pkgvername=v${pkgver}

arch=('x86_64' 'aarch64')
_barch=('x86_64-unknown-linux-gnu' 'aarch64-unknown-linux-gnu')

url="https://github.com/${_pkgauthor}/${_pkgname}"
_urlraw="https://raw.githubusercontent.com/${_pkgauthor}/${_pkgname}/${_pkgvername}"

license=('AGPL-3.0')

provides=("${_execname}")
conflicts=("${_pkgname}")
depends=('glibc' 'libgcc')

source=("COMPLETION-${pkgver}.zsh::${_urlraw}/assets/completions/_${_execname}"
		"COMPLETION-${pkgver}.bash::${_urlraw}/assets/completions/${_execname}.bash"
		"COMPLETION-${pkgver}.fish::${_urlraw}/assets/completions/${_execname}.fish")
source_x86_64=("${_pkgname}-${arch[0]}-${pkgver}.txz::${url}/releases/download/${_pkgvername}/${_archive_preffix}-${_pkgname}-${_barch[0]}.tar.xz")
source_aarch64=("${_pkgname}-${arch[1]}-${pkgver}.txz::${url}/releases/download/${_pkgvername}/${_archive_preffix}-${_pkgname}-${_barch[1]}.tar.xz")
sha256sums=('4c4594db48c0730703b559d41f510d816a713235d3013a1a65ac7bf1ae1c0bb0'
            '8410f9c081b70b7a3b3d07ecef09b9561949dc3a67eb4d58089178c08e7abeeb'
            'd1bac92fa8db338880df5e9bf7e0b6d48c9d62601fac166874d91ed70efec5bc')
sha256sums_x86_64=('00beddeabe621f24516b3faf8719d621e909b459c99a798f48777c82ddbdc3cb')
sha256sums_aarch64=('8d56b2d322b3117350bf6eb0dfeb0b113168b4fa3b000a467c27131cbc62ba68')


case ${CARCH} in
  ${arch[0]})
    _CARCH=${_barch[0]}
    ;;

  ${arch[1]})
    _CARCH=${_barch[1]}
    ;;
esac

package() {
	cd "${srcdir}/${_archive_preffix}-${_pkgname}-${_CARCH}/" || exit

	install -Dm755 "${_execname}" "${pkgdir}/usr/bin/${_execname}"

	install -Dm644 "../COMPLETION-${pkgver}.bash" "${pkgdir}/usr/share/bash-completion/completions/${_execname}"
	install -Dm644 "../COMPLETION-${pkgver}.zsh" "${pkgdir}/usr/share/zsh/site-functions/_${_execname}"
	install -Dm644 "../COMPLETION-${pkgver}.fish" "${pkgdir}/usr/share/fish/vendor_completions.d/${_execname}.fish"

	install -Dm644 "README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
