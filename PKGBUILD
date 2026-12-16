# Maintainer:  dreieck (https://aur.archlinux.org/account/dreieck)

_gitname=upcie
_pkgbase="${_gitname}"
pkgbase="${_pkgbase}-git"
pkgname=("${_pkgbase}-git") # "${_pkgbase}-docs-git"
pkgver=0.13.1+1.r484.20261210.94d75b2
pkgrel=1
pkgdesc="A set of header-only C libraries (and test tools) for user-space PCIe device interaction on Linux. Latest git checkout."
arch=('x86_64' 'i686')
url="https://github.com/safl/upcie"
license=('BSD-3-Clause')
makedepends=(
  'git'
  'meson'
  # To build documentation:
  'doxygen'
  'glibc'
  'python-breathe'
  'python-myst-parser'
  'python-linkify-it-py'
  'python-sphinx'
  'python-sphinx-copybutton'
  'python-sphinx-furo'
  'python-sphinxcontrib-mermaid'
)
checkdepends=('meson')
source=("${_pkgbase}::git+${url}.git")
sha256sums=('SKIP')

prepare() {
  cd "${srcdir}/${_pkgbase}"
  git log > git.log
}

pkgver() {
  cd "${srcdir}/${_pkgbase}"

  _ver="$(git describe --tags | sed -E -e 's|^[vV]||' -e 's|-g[0-9a-f]*$||' -e 's|-|+|g')"
  _rev="$(git rev-list --count HEAD)"
  _date="$(git log -1 --date=format:"%Y%m%d" --format="%ad")"
  _hash="$(git rev-parse --short HEAD)"

  if [ -z "${_ver}" ]; then
    error "Version could not be determined."
    return 1
  else
    printf '%s' "${_ver}.r${_rev}.${_date}.${_hash}"
  fi
}

build() {

  # _build_docs() {
  #   pushd "${srcdir}/${_pkgbase}/docs"
  #     mkdir -p "_build/doxy"
  #     doxygen "doxy.cfg"
  #   popd > /dev/null
  #   pushd "${srcdir}/${_pkgbase}/include" > /dev/null
  #     #bash
  #     #sphinx-build -W -b html "${srcdir}/${_pkgbase}/docs/src" "${srcdir}/build/docs/_build/html"
  #     sphinx-build -W -b html "../docs/src" "../docs/_build/html" # Somehow this works when executed on the terminal, but not when inside this script. WHY???
  #     #sphinx-build -W -b html "src" "_build/html"
  #   popd > /dev/null
  # }

  cd "${srcdir}"

  arch-meson "${_pkgbase}" build \
    -Dcuda-arch=native \
    -Dskip-install=false

  meson compile -C build

  # _build_docs
}

check() {
  cd "${srcdir}"
  meson test -C build
}

package_upcie-git() {
  pkgdesc="A set of header-only C libraries (and test tools) for user-space PCIe device interaction on Linux. Latest git checkout."
  depends=(
    'glibc'
  )
  provides=(
    "${_pkgbase}=${pkgver}"
    "${_pkgbase}-test-tools=${pkgver}"
  )
  conflicts=(
    "${_pkgbase}"
    "${_pkgbase}-test-tools"
  )

  cd "${srcdir}"

  meson install -C build --destdir "$pkgdir"

  # README and co
  install -Dvm644 -t "${pkgdir}/usr/share/doc/${_pkgbase}" "${srcdir}/${_pkgbase}"/{README.rst,upcie.png,git.log}

  # license
  install -Dvm644 -t "${pkgdir}/usr/share/licenses/${pkgname}"  "${srcdir}/${_pkgbase}"/LICENSE
}

package_upcie-docs-git() {
  pkgdesc="Documentation for 'upcie', a set of header-only C libraries for user-space PCIe device interaction on Linux. Latest git checkout."
  arch=('any')
  provides=(
    "${_pkgbase}-docs=${pkgver}"
  )
  conflicts=(
    "${_pkgbase}-docs"
  )

  cd "${srcdir}"

  # Documentation
  install -dvm755 "${pkgdir}/usr/share/doc/${_pkgbase}"
  cp -rv "${srcdir}/build/docs/_build/html" "${pkgdir}/usr/share/doc/${_pkgbase}/manual"

  # license
  install -Dvm644 -t "${pkgdir}/usr/share/licenses/${pkgname}"  "${srcdir}/${_pkgbase}"/LICENSE
}
