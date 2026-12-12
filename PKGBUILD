# Maintainer: lucas007 <lucaszhou007@163.com>

# Self-contained AMD SMI Python bindings from AMD's PyPI wheel. It bundles
# its own libamd_smi_python.so with an $ORIGIN rpath into amdsmi.libs/, so it
# works without /opt/rocm and without the [extra] amdsmi package.
#
# WHY THE MODULE LIVES UNDER /opt/amdsmi-py INSTEAD OF site-packages:
# [extra] amdsmi ships the same upstream sources into
# usr/lib/python3.14/site-packages/amdsmi/, so a second copy there produced
# pacman file conflicts and made the package impossible to co-install. That
# broke two separate things:
#   - end users: python-onnxruntime-rocm -> rccl -> amdsmi always pulls the
#     official package, which then collided with this one;
#   - lilac chroots: the same collision aborted the mineru rebuilds on
#     2026-12-12 05:00.
# Declaring 'provides=("amdsmi")' only moved the collision up to the virtual
# name and instead clashed with rocm-gfx90a-bin (provides=amdsmi AND
# conflicts=amdsmi). Installing to a private prefix removes the shared paths
# entirely, so no provides/conflicts trickery is needed: both packages can be
# installed in either order, and rocm-gfx90a-bin is free to be present too.
#
# The .pth entry appends /opt/amdsmi-py to sys.path. site-packages is still
# searched first, so when the official amdsmi package is installed it keeps
# priority and this copy simply stays dormant; when it is not installed
# (typically because rocm-gfx90a-bin satisfies the virtual amdsmi dependency
# without shipping an importable module), this copy is what 'import amdsmi'
# resolves to. Dist-info is relocated with the tree for the same reason: it
# is only discoverable through the .pth, so metadata never reports a stale
# duplicate next to the official distribution.
pkgname=python-amdsmi
_name=amdsmi
pkgver=27.2.0
pkgrel=6
pkgdesc='AMD System Management Interface (AMDSMI) Python bindings (private prefix, coexists with extra/amdsmi)'
arch=('x86_64')
url='https://github.com/ROCm/rocm-systems/tree/develop/projects/amdsmi'
license=('MIT')
depends=('python')
makedepends=('python-installer')
options=('!strip')
source=("${_name}-${pkgver}-py3-none-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl::https://files.pythonhosted.org/packages/91/0a/f1f4c1050ea6ea738f878f8c87ecc47102720cf601cf00e242c405132d95/amdsmi-27.2.0-py3-none-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl")
sha512sums=('9c43919aafc25174118587403262e2393e7e6aa001c5814b97d7e146fc19fbfcf30ec047da66a67ed4aa76631ad014d2b4447e64ee4244053940cad18a94e119')

package() {
  # Stage first: the wheel installs into site-packages, and the final layout
  # differs from what the wheel's RECORD expects.
  local _stage="$srcdir/stage"
  rm -rf "$_stage"
  python -m installer --destdir="$_stage" "$srcdir"/*.whl

  local _sitepkg
  _sitepkg=$(python -c "import sysconfig; from pathlib import Path; print(Path(sysconfig.get_path('purelib')).relative_to('/'))")

  # Module + vendored libs + metadata, all under the private prefix. Keeping
  # amdsmi/ and amdsmi.libs/ as siblings preserves the $ORIGIN/../amdsmi.libs
  # rpath baked into libamd_smi_python.so.
  install -dm755 "$pkgdir/opt/amdsmi-py"
  cp -a "$_stage/$_sitepkg/amdsmi" \
        "$_stage/$_sitepkg/amdsmi.libs" \
        "$_stage/$_sitepkg"/amdsmi-*.dist-info \
        "$pkgdir/opt/amdsmi-py/"

  # Single, uniquely named path hook. No official package ships a .pth, so
  # this cannot collide; being appended after site-packages keeps the
  # official copy in front when both are installed.
  install -d "$pkgdir/$_sitepkg"
  printf '%s\n' '/opt/amdsmi-py' > "$pkgdir/$_sitepkg/python-amdsmi.pth"

  install -Dm644 "$pkgdir/opt/amdsmi-py/amdsmi/LICENSE" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 "$pkgdir/opt/amdsmi-py/amdsmi/THIRD_PARTY_LICENSES/NOTICE.md" \
    "$pkgdir/usr/share/licenses/$pkgname/NOTICE.md"
}
