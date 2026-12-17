# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_pkgauthor=altlimit
_pkgname=taskr
pkgname=${_pkgname}-bin
pkgdesc="A terminal-native task runner that reads your existing .vscode/tasks.json and gives you concurrent execution, colored labeled logs, an interactive TUI, smart file watching, and more..."

pkgver=0.1.9
pkgrel=1
_pkgvername=v${pkgver}

arch=('x86_64' 'aarch64')
_barch=('linux_amd64' 'linux_arm64')

url="https://github.com/${_pkgauthor}/${_pkgname}"
_urlraw="https://raw.githubusercontent.com/${_pkgauthor}/${_pkgname}/${_pkgvername}"

license=('MIT')

depends=('glibc')
provides=("${_pkgname}")
conflicts=("${_pkgname}")

source=("README-${pkgver}.md::${_urlraw}/README.md"
		"LICENSE-${pkgver}::${_urlraw}/LICENSE")
source_x86_64=("${_pkgname}-${arch[0]}-${pkgver}::${url}/releases/download/${_pkgvername}/${_pkgname}_${_barch[0]}")
source_aarch64=("${_pkgname}-${arch[1]}-${pkgver}::${url}/releases/download/${_pkgvername}/${_pkgname}_${_barch[1]}")
sha256sums=('c348b48068f65f4a35d3e87879653bf5e9e4965db17f3e86d7624d96b6ecabc1'
            'f6e09a7cbeb53d1a2028751b614b7bb17205b28065c52682c9157d91a292bef5')
sha256sums_x86_64=('19d8d49995fc8782d7950b363abeb0e9a8ffcfeb0904f4bb5745eaa2b7cae141')
sha256sums_aarch64=('0296181c8765268fa4a3d4d4bb76d3b329394808dd3169ef50e293f457ba28a4')


package() {
	cd "${srcdir}/" || exit

	install -Dm755 "${_pkgname}-${CARCH}-${pkgver}" "${pkgdir}/usr/bin/${_pkgname}"

	install -Dm644 "README-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 "LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
