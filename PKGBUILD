# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_pkgauthor=Squirreljetpack
_pkgname=cyst
_execname=${_pkgname}
_archive_preffix=matchmaker
pkgname=${_pkgname}-bin
pkgdesc="systemd TUI and CLI"

pkgver=0.1.1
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
sha256sums=('f8f294cf30ea006716b000c05808b555295a336addca36163630be349a6554e2'
            '8410f9c081b70b7a3b3d07ecef09b9561949dc3a67eb4d58089178c08e7abeeb'
            'afd7ed2cce16880c53f49cc117c723db91d72ef04d09282c19920af9af9815d5')
sha256sums_x86_64=('c1499bdc2ee0f5f9d90f429c5b8c2d0b7da22e142e84aff55e2887f2c284520a')
sha256sums_aarch64=('498aa2552da06a4122e16baca1a249eef58388471856b0fde0c53d217cb927c2')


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
