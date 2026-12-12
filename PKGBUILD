# Maintainer: lucas007 <lucaszhou007@163.com>

# Self-contained AMD SMI Python bindings. The PyPI wheel bundles its own
# libamd_smi_python.so (with an $ORIGIN rpath to amdsmi.libs/) so it works
# independently of /opt/rocm.
#
# Provides the virtual 'amdsmi' name so consumers pulling the official
# extra/amdsmi transitively (python-onnxruntime-rocm -> rccl -> amdsmi) are
# satisfied by this injected package instead. official extra/amdsmi 10.2-1
# ships the very same 27.2 site-packages/amdsmi tree, so installing both in
# one chroot produced a file conflict that killed every lilac rebuild that
# depends on onnxruntime-rocm (mineru-rocm and mineru-rocm-gfx90a-git on
# 2026-12-12). No 'conflicts' is declared: rocm-gfx90a-bin (injected as a
# build-only toolchain into the vllm gfx90a GPU chroot) also provides amdsmi
# and declares conflicts=amdsmi; pacman tolerates a package conflicting
# with a virtual name it provides itself, so adding conflicts here could
# only needlessly collide with that toolchain injection.
pkgname=python-amdsmi
_name=amdsmi
pkgver=27.2.0
pkgrel=4
pkgdesc='AMD System Management Interface (AMDSMI) Python bindings'
arch=('x86_64')
url='https://github.com/ROCm/rocm-systems/tree/develop/projects/amdsmi'
license=('MIT')
depends=('python')
provides=('amdsmi')
makedepends=('python-installer')
options=('!strip')
source=("${_name}-${pkgver}-py3-none-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl::https://files.pythonhosted.org/packages/91/0a/f1f4c1050ea6ea738f878f8c87ecc47102720cf601cf00e242c405132d95/amdsmi-27.2.0-py3-none-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl")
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
