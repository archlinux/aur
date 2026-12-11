# Maintainer: lucas007 <lucaszhou007@163.com>

# Self-contained AMD SMI Python bindings. The PyPI wheel bundles its own
# libamd_smi_python.so (with an $ORIGIN rpath to amdsmi.libs/) so it works
# independently of /opt/rocm and does not collide with rocm-gfx90a-bin's
# virtual 'amdsmi' provider/conflict (no provides/conflicts declared here).
pkgname=python-amdsmi
_name=amdsmi
pkgver=27.2.0
pkgrel=1
pkgdesc='AMD System Management Interface (AMDSMI) Python bindings'
arch=('x86_64')
url='https://github.com/ROCm/rocm-systems/tree/develop/projects/amdsmi'
license=('MIT')
depends=('python')
makedepends=('python-installer')
options=('!strip')
source=("${_name}-${pkgver}-py3-none-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl::https://files.pythonhosted.org/packages/91/0a/f1f4c1050ea6ea738f878f8c87ecc47102720cf601cf00e242c405132d95/${_name}-${pkgver}-py3-none-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl")
sha512sums=('9c43919aafc25174118587403262e2393e7e6aa001c5814b97d7e146fc19fbfcf30ec047da66a67ed4aa76631ad014d2b4447e64ee4244053940cad18a94e119')

package() {
  python -m installer --destdir="$pkgdir" "$srcdir"/*.whl

  local _amdsmi_dir
  _amdsmi_dir=$(python -c "import sysconfig; from pathlib import Path; print(Path(sysconfig.get_path('purelib')).relative_to('/') / 'amdsmi')")

  install -Dm644 "$pkgdir/$_amdsmi_dir/LICENSE" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 "$pkgdir/$_amdsmi_dir/THIRD_PARTY_LICENSES/NOTICE.md" \
    "$pkgdir/usr/share/licenses/$pkgname/NOTICE.md"
}
