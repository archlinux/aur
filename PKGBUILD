# Maintainer: taotieren <admin@taotieren.com>

pkgname=python-drissionpage-mcp
_name=${pkgname#python-}
pkgver=0.8.5
pkgrel=1
pkgdesc="Professional browser automation for Codex, Claude Code, and MCP clients powered by DrissionPage"
provides=(${pkgname})
conflicts=(${pkgname})
arch=('any')
url="https://github.com/jumodada/Drissionpage-MCP-Server"
_pydeps=(
    mcp
    drissionpage # AUR
    pydantic
    typing_extensions
)
depends=('python'
    "${_pydeps[@]/#/python-}")
makedepends=(
    git
    'python-build'
    'python-installer'
    'python-setuptools'
    'python-wheel'
)
# checkdepends=(
#     python-pytest
#     python-pytest-asyncio
#     python-pytest-cov
# )
license=('Apache-2.0')
source=("${_name}::git+${url}.git#tag=v$pkgver")
sha256sums=('78fe678fbe79cacc301664b37654f4b40fba9b0d43389021c721ccfa5327449a')

prepare() {
    git -C "${srcdir}/${_name}" clean -dfx
    
    sed -i -E 's/"([[:alnum:]_.-]+(\[[^]]+\])?)[[:space:]]*(===|==|~=|>=|<=|!=|>|<)[^";]*/"\1/g' \
        "${srcdir}/${_name}/pyproject.toml"
}

build() {
    cd "${srcdir}/${_name}"
    python -m build --wheel --no-isolation
}

# check() {
# 	cd "${srcdir}/${_name}"
	
#     export PYTHONPATH="${srcdir}${PYTHONPATH:+:${PYTHONPATH}}"
# 	pytest -x
# }

package() {
    cd "${srcdir}/${_name}"
    python -m installer --destdir="${pkgdir}" dist/*.whl
    install -vDm0644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}
