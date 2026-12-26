# Maintainer: Yakov Till <yakov.till@gmail.com>

_pypi='https://files.pythonhosted.org/packages'
_pyname=lief
pkgname=python-${_pyname}-bin
# 1.0.0 is upstream's latest release, but every wheel it publishes for a standard
# (GIL-enabled) CPython 3.14 fails to import: it references _Py_MergeZeroLocalRefcount,
# a free-threaded-only symbol, and only a cp314t wheel exists beside the abi3 one.
# 0.17.6 is the newest release carrying a cp314 wheel that loads.
pkgver=0.17.6
pkgrel=1
pkgdesc='Library to instrument executable formats (Python bindings, prebuilt)'
arch=('x86_64' 'aarch64')
url='https://lief.re'
license=('Apache-2.0')
depends=('glibc' 'libgcc' 'libstdc++.so' 'python')
makedepends=('python-installer')
provides=("python-${_pyname}")
conflicts=("python-${_pyname}")
options=('!debug')

_whl_x86_64="lief-${pkgver}-cp314-cp314-manylinux_2_28_x86_64.whl"
_whl_aarch64="lief-${pkgver}-cp314-cp314-manylinux2014_aarch64.whl"
case "${CARCH:-x86_64}" in
  x86_64) _whl="${_whl_x86_64}" ;;
  aarch64) _whl="${_whl_aarch64}" ;;
esac
noextract=("${_whl_x86_64}" "${_whl_aarch64}")
source=("lief-${pkgver}-LICENSE::https://raw.githubusercontent.com/lief-project/LIEF/${pkgver}/LICENSE")
sha256sums=('94a5b753e8d799c7aa0c0c4899c5d5f9be1a940cba73f61c6396f32db790a0be')
sha256sums_x86_64=('365bf48528339a0d9a5c993b0a54f5c3bb8fcd11ca85797c79f9ae6179777492')
sha256sums_aarch64=('b5885e8a422066f3691b9707045b85d9728eaba621991def0b4e0044b0b0b063')
source_x86_64=("${_whl_x86_64}::${_pypi}/cp314/l/lief/${_whl_x86_64}")
source_aarch64=("${_whl_aarch64}::${_pypi}/cp314/l/lief/${_whl_aarch64}")

latestver() {
  curl -fsSL "https://pypi.org/pypi/${_pyname}/json" |
    python -c '
import json, os, re, sys
arch = os.environ.get("CARCH", "x86_64")
for version, files in json.load(sys.stdin)["releases"].items():
    if any(re.fullmatch(rf"lief-{re.escape(version)}-cp314-cp314-manylinux.*_{arch}\.whl", f["filename"]) for f in files):
        print(version)
' | sort -V | tail -1
}

check() {
  local tmp
  tmp=$(mktemp -d)
  python -m zipfile -e "${srcdir}/${_whl}" "${tmp}"
  PYTHONPATH="${tmp}" python -c 'import lief; assert lief.ELF'
  rm -rf "${tmp}"
}

package() {
  python -m installer --destdir="${pkgdir}" "${srcdir}/${_whl}"

  local site
  site=$(python -c 'import sysconfig; print(sysconfig.get_path("purelib"))')
  # The wheel ships the extension non-executable, so makepkg's soname scan skips it
  # and leaves the libstdc++ dependency unversioned.
  chmod 755 "${pkgdir}${site}"/lief/*.so

  install -Dm644 "${srcdir}/lief-${pkgver}-LICENSE" \
      "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
