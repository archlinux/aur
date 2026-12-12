# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

pkgname="network-sandbox-engine"
pkgver=3.0.0
pkgrel=1
pkgdesc="A Linux engine for deterministic nftables firewall testing inside isolated network namespaces"

_git_author="onyks-os"
_git_name="NetworkSandboxEngine"
_git_version="v${pkgver}"

_pypi_package="${pkgname}"
_pypi_version="${pkgver}"

_execname=nse-runner

license=('MIT')
arch=('any')

_url_pypi="https://pypi.org/project/${_pypi_package}/"
_url_github="https://github.com/${_git_author}/${_git_name}"
url="${_url_github}"

provides=("${_execname}")

makedepends=('python-setuptools' 'python-build' 'python-installer')
depends=('nftables' 'iproute2' 'util-linux' 'python' 'python-typing_extensions' 'python-pydantic' 'python-yaml' 'python-scapy')
optdepends=()

source=("git+${_url_github}.git#tag=${_git_version}")
# source=("https://files.pythonhosted.org/packages/source/${_pypi_package::1}/${_pypi_package//-/_}/${_pypi_package//-/_}-${_pypi_version}.tar.gz")
# source=("${_pypi_package}-${_pypi_version}.tar.gz::${_url_github}/archive/refs/tags/${_git_version}.tar.gz")
sha256sums=('db4126abe7499eb11916c43b342f3238a96cf1565ff470c8b02129fe62e14437')

build() {
	cd "${srcdir}/${_git_name}/" || exit
	# cd "${srcdir}/${_pypi_package}-${_pypi_version}/" || exit
	# cd "${srcdir}/${_git_name}-${_git_version#v}/" || exit

	# Use standard Python tools to build a 'wheel' (.whl) package, into $srcdir so that nothing is written to the checkout.
	# --no-isolation tells it to use the system's python-build dependencies (listed in makedepends) rather than downloading them in a temporary virtual environment.
	python -m build --wheel --no-isolation
}

package() {
	cd "${srcdir}/${_git_name}/" || exit
	# cd "${srcdir}/${_pypi_package}-${_pypi_version}/" || exit
	# cd "${srcdir}/${_git_name}-${_git_version#v}/" || exit

	# Use python-installer to extract the wheel built in the previous step and place its contents (the Python code and the 'nse-runner' executable command) into $pkgdir.
	python -m installer --destdir="${pkgdir}" dist/*.whl

	# Install some examples.
	install -dm755 "${pkgdir}/usr/share/${pkgname}"
	cp -rfa "examples" "${pkgdir}/usr/share/${pkgname}/"

	# Install some documentation.
	install -Dm644 "README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	# Install the license file (required by Arch Linux standards for MIT).
	install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
