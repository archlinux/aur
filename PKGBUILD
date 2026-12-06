# Maintainer: markusressel <mail+archlinuxaur@markusressel.de>
#
# This file is maintained in https://github.com/markusressel/openhasp-config-manager/tree/main/packaging/aur/openhasp-config-manager
# and published to the AUR with packaging/aur/publish.sh (see RELEASING.md). Don't edit it on the AUR directly.
#
# Built from the source of the release tag, for the system's Python. The dependencies that Arch Linux has are taken
# from its repositories. The ones it doesn't have (or not in the version needed) are pure Python and installed from
# PyPI, in the versions of uv.lock, into the package's own environment /usr/lib/openhasp-config-manager (a venv
# that sees the system's site-packages), so they can't conflict with other packages.
pkgbase=openhasp-config-manager
pkgname=('openhasp-config-manager' 'openhasp-config-manager-gui')
pkgver=0.12.0
pkgrel=1
pkgdesc="Design, check and deploy the pages of all your openHASP plates from one config directory"
arch=('any')
url="https://github.com/markusressel/openhasp-config-manager"
license=('AGPL-3.0-or-later')
# the environment is made for the Python of the build (lib/python3.14): a new minor version of Python needs a new
# build, and pacman refuses to upgrade Python under it instead of leaving a command that doesn't start
_python=3.14
# those of openhasp-config-manager; here, not in its package(), so makepkg installs them for check()
depends=("python>=${_python}" "python<3.15" 'python-aiohttp' 'python-click' 'python-frozenlist' 'python-jinja'
         'python-multidict' 'python-orjson' 'python-paho-mqtt' 'python-pillow' 'python-requests' 'python-wcwidth'
         'python-yaml' 'python-yarl')
makedepends=('python-build' 'python-installer' 'python-hatchling' 'python-wheel' 'python-setuptools')
# check() checks the versions of the GUI's dependencies too
checkdepends=('python-packaging' 'python-pfzy' 'python-pyqt6' 'python-qtawesome' 'python-watchdog')

# not in the Arch Linux repositories: the versions of uv.lock (CI checks that they match)
_aiomqtt=2.5.1
_py_range_parse=1.0.6
_telnetlib3=5.0.3
_temppathlib=1.2.0
# the GUI's
_segno=1.6.6

_pypi=https://files.pythonhosted.org/packages
source=("${pkgbase}-${pkgver}.tar.gz::${url}/archive/refs/tags/${pkgver}.tar.gz"
        "${_pypi}/py3/a/aiomqtt/aiomqtt-${_aiomqtt}-py3-none-any.whl"
        "${_pypi}/py3/p/py-range-parse/py_range_parse-${_py_range_parse}-py3-none-any.whl"
        "${_pypi}/py3/t/telnetlib3/telnetlib3-${_telnetlib3}-py3-none-any.whl"
        "${_pypi}/source/t/temppathlib/temppathlib-${_temppathlib}.tar.gz"
        "${_pypi}/py3/s/segno/segno-${_segno}-py3-none-any.whl")
noextract=("aiomqtt-${_aiomqtt}-py3-none-any.whl"
           "py_range_parse-${_py_range_parse}-py3-none-any.whl"
           "telnetlib3-${_telnetlib3}-py3-none-any.whl"
           "segno-${_segno}-py3-none-any.whl")
# the first one (the release) is filled in by publish.sh
sha256sums=('a54d16614ec5151bd4749f8c5e3400bcc78957dac9204cd673560439b963de8a'
            'fd58c3593160e4d475d90ce911cdfc4239cd64de96b0ba22edf6c86bd7afa278'
            'fe11726763a58b0fc376525440bc3bb07d39b4c1ee84809ad12b2f719f461ca5'
            'e9a79de5c1b51145c080f566c5eca9dce1c8826595e1ef09b5569635376bd614'
            '993356dce9544b432a6202227640fc8b5aced3fbd828dff0f5d5ebaac2330f58'
            '28c7d081ed0cf935e0411293a465efd4d500704072cdb039778a2ab8736190c7')

_env=/usr/lib/openhasp-config-manager

build() {
	python -c "import sys; sys.exit(sys.version_info[:2] != (${_python/./, }) and 'the PKGBUILD is made for Python ${_python}')"
	cd "${srcdir}/${pkgbase}-${pkgver}"
	python -m build --wheel --no-isolation --outdir "${srcdir}/wheels"
	cd "${srcdir}/temppathlib-${_temppathlib}"
	python -m build --wheel --no-isolation --outdir "${srcdir}/wheels"
}

check() {
	# everything installed into a venv like the one of the packages, then run from there
	local env="${srcdir}/check-env"
	rm -rf "${env}"
	python -m venv --without-pip --system-site-packages "${env}"
	"${env}/bin/python" -m installer --no-compile-bytecode "${srcdir}"/wheels/*.whl "${srcdir}"/*.whl
	# the requirements of pyproject.toml (with the GUI's), and those of the packages from PyPI, are met by the Arch
	# Linux packages and the ones of PyPI
	"${env}/bin/python" -I - << 'EOF'
import importlib.metadata
from packaging.requirements import Requirement

missing = []
projects = ("openhasp-config-manager", "aiomqtt", "py-range-parse", "telnetlib3", "temppathlib", "segno")
for text in (text for project in projects for text in importlib.metadata.requires(project) or []):
    requirement = Requirement(text)
    if requirement.marker is not None and not requirement.marker.evaluate({"extra": "gui"}):
        continue
    try:
        version = importlib.metadata.version(requirement.name)
    except importlib.metadata.PackageNotFoundError:
        missing.append(f"{requirement}: not installed")
        continue
    if not requirement.specifier.contains(version, prereleases=True):
        missing.append(f"{requirement}: {version} installed")
if missing:
    raise SystemExit("unmet requirements:\n" + "\n".join(missing))
EOF
	cd "${srcdir}/${pkgbase}-${pkgver}"
	"${env}/bin/openhasp-config-manager" --version
	"${env}/bin/openhasp-config-manager" check -c tests/_test_cfg_root > /dev/null
}

# _install <wheel>...: installs the wheels into the package's environment
_install() {
	python -m installer --destdir="${pkgdir}" --prefix="${_env}" "$@"
}

# _install_licenses <project>...: the license files of the projects installed from PyPI
_install_licenses() {
	local project file found
	for project in "$@"; do
		found=false
		for file in "${pkgdir}${_env}/lib/python${_python}/site-packages/${project}"-*.dist-info/{LICENSE*,licenses/*}; do
			[ -f "${file}" ] || continue
			install -Dm644 "${file}" "${pkgdir}/usr/share/licenses/${pkgname}/${project}/${file##*/}"
			found=true
		done
		[ "${found}" = true ] || { echo "no license file of ${project}" >&2; return 1; }
	done
}

package_openhasp-config-manager() {
	# the code of the GUI is part of this package (namcap reports its imports of PyQt6 etc.), its dependencies are
	# those of openhasp-config-manager-gui
	optdepends=('openhasp-config-manager-gui: the editor (openhasp-config-manager gui) and the preview command')
	license+=('MIT' 'BSD-3-Clause' 'ISC')

	# /usr/bin/python, not the one found first on the PATH (e.g. /usr/sbin/python): the venv links to it
	/usr/bin/python -m venv --without-pip --system-site-packages "${pkgdir}${_env}"
	# what refers to the build directory (the command that made the venv, the scripts to activate it) or isn't needed
	sed -i '/^command = /d' "${pkgdir}${_env}/pyvenv.cfg"
	rm -r "${pkgdir}${_env}"/bin/activate* "${pkgdir}${_env}"/bin/Activate.ps1 "${pkgdir}${_env}/.gitignore" \
		"${pkgdir}${_env}/include"

	_install "${srcdir}"/wheels/*.whl "${srcdir}/aiomqtt-${_aiomqtt}-py3-none-any.whl" \
		"${srcdir}/py_range_parse-${_py_range_parse}-py3-none-any.whl" \
		"${srcdir}/telnetlib3-${_telnetlib3}-py3-none-any.whl"
	_install_licenses aiomqtt py_range_parse telnetlib3 temppathlib
	# py_range_parse's wheel has its tests as a top-level package "tests"
	rm -r "${pkgdir}${_env}/lib/python${_python}/site-packages/tests"
	# installer writes the commands for /usr/bin/python, which doesn't see the environment: ours for its Python
	# instead, and none of telnetlib3's; also not the venv's link "pi-thon" (with a Greek letter, which bsdtar can't
	# store in the C locale)
	find "${pkgdir}${_env}/bin" -mindepth 1 -not -name python -not -name 'python3*' -delete
	install -Dm755 /dev/stdin "${pkgdir}/usr/bin/openhasp-config-manager" << EOF
#!${_env}/bin/python
import sys

from openhasp_config_manager.launcher import main

sys.exit(main())
EOF

	cd "${srcdir}/${pkgbase}-${pkgver}"
	install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
	install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

package_openhasp-config-manager-gui() {
	pkgdesc="The GUI of openhasp-config-manager: a page editor with a preview of the plates"
	# its code is part of openhasp-config-manager; not "=${pkgver}": an AUR helper may install openhasp-config-manager
	# first, which must not break this package
	# qt6-declarative: Qt Quick, tk: the splash screen (Python's tkinter), which shows before Qt is loaded
	depends=("openhasp-config-manager>=${pkgver}" "python>=${_python}" "python<3.15" 'python-pyqt6' 'qt6-base'
	         'qt6-declarative' 'tk' 'hicolor-icon-theme' 'python-pfzy' 'python-qtawesome'
	         'python-watchdog')
	license+=('BSD-3-Clause')

	_install "${srcdir}/segno-${_segno}-py3-none-any.whl"
	_install_licenses segno
	# segno's command line tool and its man page: not needed by the GUI
	rm -r "${pkgdir}${_env}/bin" "${pkgdir}${_env}/share"

	cd "${srcdir}/${pkgbase}-${pkgver}"
	install -Dm644 packaging/openhasp-config-manager.desktop \
		"${pkgdir}/usr/share/applications/openhasp-config-manager.desktop"
	install -Dm644 docs/images/icon.svg "${pkgdir}/usr/share/icons/hicolor/scalable/apps/openhasp-config-manager.svg"
	install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
