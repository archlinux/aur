# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

pkgname="transparent-tor-proxy"
pkgver=0.5.2
pkgrel=1
pkgdesc="A Linux CLI tool that transparently routes all system traffic through the Tor network using nftables"

_git_author="onyks-os"
_git_name="TransparentTorProxy"
_git_version="v${pkgver}"

_pypi_package="${pkgname}"
_pypi_version="${pkgver}"

_execname=ttp

license=('MIT')
arch=('any')

_url_pypi="https://pypi.org/project/${_pypi_package}/"
_url_github="https://github.com/${_git_author}/${_git_name}"
url="${_url_github}"

provides=("${_execname}")

makedepends=('python-setuptools' 'python-build' 'python-installer' 'python-wheel' 'python-hatchling')
depends=('tor' 'nftables' 'polkit' 'python' 'python-stem' 'python-typer' 'python-rich')
optdepends=('apparmor: required for managed Tor when the kernel selects AppArmor'
			'networkmanager: required VPN mode'
			'wireguard-tools: required VPN mode')

backup=("etc/${_execname}/${_execname}.conf")

source=("git+${_url_github}.git#tag=${_git_version}")
# source=("https://files.pythonhosted.org/packages/source/${_pypi_package::1}/${_pypi_package//-/_}/${_pypi_package//-/_}-${_pypi_version}.tar.gz")
# source=("${_pypi_package}-${_pypi_version}.tar.gz::${_url_github}/archive/refs/tags/${_git_version}.tar.gz")
sha256sums=('e4401f32228ac3bfaacde792f71447777cc1519674293cb30c5d7ddeee7e488b')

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

	# Use python-installer to extract the wheel built in the previous step and place its contents (the Python code and the 'ttp' executable command) into $pkgdir.
	python -m installer --destdir="${pkgdir}" dist/*.whl

	# The settings file is optional; every value in it is a built-in default.
	install -Dm644 "assets/${_execname}.conf.example" "${pkgdir}/etc/${_execname}/${_execname}.conf"

	# The session watchdog's service account (ttp-watchdog). Without it the watchdog runs as root, without NoNewPrivileges or a capability bound.
	install -Dm644 "packaging/${pkgname}.sysusers" "${pkgdir}/usr/lib/sysusers.d/${pkgname}.conf"
	# Lets ttp-watchdog restart ttp-tor.service and ttp-watchdog.service, and nothing else.
	install -Dm644 "ttp/resources/polkit/50-ttp-watchdog.rules" "${pkgdir}/usr/share/polkit-1/rules.d/50-ttp-watchdog.rules"

	# Optional: `systemctl enable --now ttp` to start a session at boot.
	install -Dm644 "packaging/${_execname}.service" "${pkgdir}/usr/lib/systemd/system/${_execname}.service"

	# Manpage
	install -Dm644 "packaging/${_execname}.1" "${pkgdir}/usr/share/man/man1/${_execname}.1"

	# Install some documentation.
	install -Dm644 "README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
	install -Dm644 "docs/bridges.md" "${pkgdir}/usr/share/doc/$pkgname/BRIDGES.md"
	install -Dm644 "docs/profiles.md" "${pkgdir}/usr/share/doc/$pkgname/PROFILES.md"
	install -Dm644 "docs/web/how-to/vpn.md" "${pkgdir}/usr/share/doc/$pkgname/VPN.md"
	install -Dm644 "docs/interfaces.md" "${pkgdir}/usr/share/doc/$pkgname/INTERFACES.md"
	install -Dm644 "docs/web/how-to/apparmor.md" "${pkgdir}/usr/share/doc/$pkgname/APPARMOR.md"
	install -Dm644 "docs/web/how-to/session-observations.md" "${pkgdir}/usr/share/doc/$pkgname/SESSION-OBSERVATIONS.md"

	# Install the license file (required by Arch Linux standards for MIT).
	install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
