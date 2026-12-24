# Maintainer: agony <27015 at riseup dot net>
# Contributor: Daniël Nazarkin <aur@danicatgames.nl>

pkgname=zensical-bin
_name=zensical
pkgver=0.1.8
pkgrel=1
pkgdesc='A modern static site generator designed to simplify building and maintaining project documentation (prebuilt)'
arch=('x86_64' 'aarch64')
url='https://github.com/zensical/zensical'
license=('MIT')
depends=('glibc' 'libgcc' 'python' 'python-click' 'python-jinja' 'python-markdown'
         'python-markupsafe' 'python-pathspec' 'python-pygments' 'python-pymdown-extensions'
         'python-tomli' 'python-yaml' 'python-zensical-ui')
makedepends=('python-installer')
optdepends=('jupyter-nbconvert: mkdocs-jupyter plugin'
            'mkdocs-autorefs: mkdocstrings plugin'
            'mkdocstrings: mkdocstrings plugin'
            'mkdocstrings-python: mkdocstrings plugin'
            'python-beautifulsoup4: mkdocs-jupyter plugin'
            'python-jupytext: mkdocs-jupyter plugin'
            'python-markdown-exec: markdown-exec blocks'
            'python-mistune: mkdocs-jupyter plugin'
            'python-pandas: table_reader extension'
            'python-tabulate: table_reader extension'
            'python-traitlets: mkdocs-jupyter plugin')
provides=("${_name}=${pkgver}")
conflicts=("${_name}")
options=('!debug')
source_x86_64=("https://files.pythonhosted.org/packages/cp311/${_name::1}/${_name}/${_name}-${pkgver}-cp311-abi3-manylinux2014_x86_64.manylinux_2_17_x86_64.whl")
source_aarch64=("https://files.pythonhosted.org/packages/cp311/${_name::1}/${_name}/${_name}-${pkgver}-cp311-abi3-manylinux2014_aarch64.manylinux_2_17_aarch64.whl")
noextract=("${_name}-${pkgver}-cp311-abi3-manylinux2014_x86_64.manylinux_2_17_x86_64.whl"
           "${_name}-${pkgver}-cp311-abi3-manylinux2014_aarch64.manylinux_2_17_aarch64.whl")
sha256sums_x86_64=('852ad7d2bb03344fd8a281e62042274090eeae1ef02dc6f7d02684ae6072febe')
sha256sums_aarch64=('f15fe726fd24910142ec4b98e6087ecb75f32cacf7e02a81e6e5e28de44170cb')

check() {
  rm -rf test test-site
  python -m installer --destdir="${srcdir}/test" "${_name}-${pkgver}"-*.whl
  local _site=("${srcdir}"/test/usr/lib/python3*/site-packages)
  PYTHONPATH="${_site[0]}" python -m zensical new test-site
  cd test-site
  PYTHONPATH="${_site[0]}" python -m zensical build --strict
}

package() {
  python -m installer --destdir="${pkgdir}" "${_name}-${pkgver}"-*.whl
  local _site=("${pkgdir}"/usr/lib/python3*/site-packages)
  install -Dm644 "${_site[0]}/${_name}-${pkgver}.dist-info/licenses/LICENSE.md" \
    -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
