# Maintainer: taotieren <admin@taotieren.com>

pkgname=python-pyfatfs-git
_name=${pkgname%-git}
_name=${_name#python-}
pkgver=1.1.0.r0.g5590fb8
pkgrel=1
pkgdesc="FAT12/FAT16/FAT32 implementation with VFAT support"
provides=(${pkgname%-git})
conflicts=(${pkgname%-git})
arch=('any')
url="https://github.com/nathanhi/pyfatfs"
_pydeps=(
    fs
)
depends=(
    'python'
    "${_pydeps[@]/#/python-}"
)
makedepends=(
    git
    'python-build'
    'python-installer'
    'python-setuptools'
    'python-setuptools-scm'
    'python-wheel'
)
checkdepends=(
    python-pytest
    python-pytest-mock
)
optdepends=()
license=('MIT')
options=(!debug)
source=("${_name}::git+${url}.git")
sha256sums=('SKIP')

pkgver() {
  cd "${srcdir}/${_name}"
  (
    set -o pipefail
    git describe --long --tag --abbrev=7 2>/dev/null | sed 's/^v//g;s/\([^-]*-g\)/r\1/;s/-/./g' ||
      printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
  )
}

prepare() {
    git -C "${srcdir}/${_name}" clean -dfx

    sed -i -E 's/(setuptools(_scm)?(\[[^]]+\])?)[[:space:]]*(===|==|~=|>=|<=|!=|>|<)[[:space:]]*[0-9][0-9A-Za-z.+_!-]*/\1/g' \
        "${srcdir}/${_name}/pyproject.toml"
}

build() {
    cd "${srcdir}/${_name}"
    python -m build --wheel --no-isolation
}

check() {
	cd "${srcdir}/${_name}"

    local stubdir="${srcdir}/pyfatfs-stubs"
    install -d "${stubdir}"
    cat > "${stubdir}/pkg_resources.py" <<'PYEOF'
import importlib.metadata as _md


def declare_namespace(name):
    pass


def iter_entry_points(group, name=None):
    return (ep for ep in _md.entry_points().select(group=group)
            if name is None or ep.name == name)
PYEOF
    export PYTHONPATH="${stubdir}:${srcdir}/${_name}${PYTHONPATH:+:${PYTHONPATH}}"
    pytest -x
}

package() {
    cd "${srcdir}/${_name}"
    python -m installer --destdir="${pkgdir}" dist/*.whl
    install -vDm644 README.rst CHANGELOG.rst CONTRIBUTING.rst -t "${pkgdir}/usr/share/doc/${pkgname}/"
    install -vDm644 LICENSE* -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}
