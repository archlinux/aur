# Maintainer: Umar Alfarouk <medrivia@gmail.com>

_pkgname=procfunc
pkgname=${_pkgname}-bin
pkgver=0.36.0
pkgrel=1
pkgdesc='Function-oriented abstractions for procedural 3D generation in Blender (bundled CPython 3.11 venv)'
arch=('x86_64')
url='https://github.com/princeton-vl/procfunc'
license=('BSD-3-Clause')
depends=('libgcc' 'libstdc++' 'libgomp' 'libglvnd' 'libx11' 'libxi' 'libxrender' 'libxfixes' 'libxxf86vm' 'libxkbcommon' 'fontconfig' 'freetype2' 'zlib')
makedepends=('uv')
provides=("${_pkgname}=$pkgver")
conflicts=("${_pkgname}")
options=('!debug' '!strip')
_installroot="/opt/${_pkgname}"
source=("LICENSE-${pkgver}::${url}/raw/refs/tags/v${pkgver}/LICENSE.md")
sha256sums=('adb1c4d8998ff5d06df8a0e8396f8be9ecef3c3be92b3964e73dd43539e0c929')

build() {
  cd "${srcdir}"

  # Vendor an isolated, relocatable CPython 3.11 (python-build-standalone). Arch
  # ships no 3.11 and the system interpreter is PEP 668 externally-managed, so we
  # provision one under $srcdir instead of touching the system. UV_PYTHON_BIN_DIR
  # keeps the shim out of the user's ~/.local/bin.
  UV_PYTHON_INSTALL_DIR="${srcdir}/pybase" \
  UV_PYTHON_BIN_DIR="${srcdir}/pybin" \
    uv python install 3.11

  local _pybin
  _pybin="$(readlink -f "$(UV_PYTHON_INSTALL_DIR="${srcdir}/pybase" uv python find 3.11)")"

  # Install procfunc and its pinned deps into the standalone interpreter. Its
  # EXTERNALLY-MANAGED marker trips PEP 668, hence --break-system-packages (the
  # interpreter lives under $srcdir and is discarded with the build tree).
  UV_PYTHON="${_pybin}" uv pip install --break-system-packages \
    "${_pkgname}==${pkgver}"
}

package() {
  local _pybin _pydir _old
  _pybin="$(readlink -f "$(UV_PYTHON_INSTALL_DIR="${srcdir}/pybase" uv python find 3.11)")"
  _pydir="$(dirname "$(dirname "${_pybin}")")"
  _old="$(cd "${_pydir}" && pwd)"

  install -dm755 "${pkgdir}${_installroot}"
  cp -a "${_pydir}/." "${pkgdir}${_installroot}/"

  # Rewrite the absolute interpreter path baked into generated console-script
  # shebangs so they point at the installed location.
  while IFS= read -r -d '' _f; do
    sed -i "1s|^#!${_old}.*|#!${_installroot}/bin/python3.11|" "${_f}"
  done < <(find "${pkgdir}${_installroot}/bin" -type f -perm -u=x -print0)

  install -Dm755 /dev/stdin "${pkgdir}/usr/bin/${_pkgname}" <<EOF
#!/bin/sh
exec ${_installroot}/bin/${_pkgname} "\$@"
EOF

  install -Dm644 "${srcdir}/LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
