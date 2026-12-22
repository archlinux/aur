# Maintainer: taotieren <admin@taotieren.com>

pkgname=python-bflb-flash-command-uart
_name=${pkgname#python-}
_name=${_name//-/_}
pkgver=1.4.3.post3
pkgrel=1
pkgdesc="Bouffalolab Flash Command Tool"
arch=('any')
url="https://pypi.org/project/${_name}"
license=('MIT')
groups=()
_pydeps=(
    configobj
    cryptography 
    pylink-square
    pyserial
)
depends=(
    python
    "${_pydeps[@]/#/python-}"
    #AUR   
    python-pycklink
)
_pymakedeps=(
    build
    installer
    wheel
    setuptools)
makedepends=(
    "${_pymakedeps[@]/#/python-}")
options=('!strip')
optdepends=(
    "python-bflb-fw-post-proc: Bouffalolab Firmware Post Proc"
    "python-bflb-mcu-tool: BOUFFALOLAB MCU TOOL"
    "python-bflb-mcu-tool-uart: Bouffalolab Iot Tool uart"
	"python-bflb-iot-tool: BOUFFALOLAB IOT TOOL"
    "python-bflb-iot-tool-uart: Bouffalolab Mcu Tool uart"
)
source=("${_name}-${pkgver}.tar.gz::https://files.pythonhosted.org/packages/source/${_name::1}/$_name/$_name-$pkgver.tar.gz")
noextract=()
sha256sums=('b120f0b97263170dbfe14049be75fc0972b3eb8f20dd9986a135b54882ee0f86')

build() {
    cd "${srcdir}/${_name}-${pkgver}"
    python -m build --wheel --no-isolation
}

package() {
    cd "${srcdir}/${_name}-${pkgver}"
    python -m installer --destdir="${pkgdir}" dist/*.whl
    install -Dm 644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
