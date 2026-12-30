# Maintainer: Daniel Kozak <kozzi11@gmail.com>

pkgname=python-ziglang
_pkgname=ziglang
_zigver=0.17.1
pkgver=${_zigver}
pkgrel=2
pkgdesc='Zig is a general-purpose programming language and toolchain for maintaining robust, optimal, and reusable software (built from zig-pypi source)'
arch=('x86_64' 'aarch64')
url='https://codeberg.org/ziglang/zig-pypi'
license=('MIT')
depends=('python')
makedepends=('python-wheel' 'python-installer')
options+=(!debug)

# zig-pypi repository snapshot (rolling main branch)
# Pin to a specific commit hash for reproducible builds
source=("zig-pypi-main.tar.gz::https://codeberg.org/ziglang/zig-pypi/archive/main.tar.gz")
source_x86_64=("zig-x86_64-linux-${_zigver}.tar.xz::https://ziglang.org/download/${_zigver}/zig-x86_64-linux-${_zigver}.tar.xz")
source_aarch64=("zig-aarch64-linux-${_zigver}.tar.xz::https://ziglang.org/download/${_zigver}/zig-aarch64-linux-${_zigver}.tar.xz")
sha256sums=('fc5296a563149daa475969c9aaea5c09b719f74b39814cc4bbc719f124436754')
sha256sums_x86_64=('3581863e3cbcfd0fce0efc682ce7e9e93da96668a977791d356a26d2a7e9b17a')
sha256sums_aarch64=('a1546d5646eb184437918d6635ca6b762a0e889eac09cef720ee7a1ed3fe7795')

build() {
    cd "${srcdir}/zig-pypi"

    case "$CARCH" in
        x86_64)
            zig_platform="x86_64-linux"
            zig_tarball="${srcdir}/zig-x86_64-linux-${_zigver}.tar.xz"
            ;;
        aarch64)
            zig_platform="aarch64-linux"
            zig_tarball="${srcdir}/zig-aarch64-linux-${_zigver}.tar.xz"
            ;;
    esac

    # Use make_wheels.py logic to build the wheel from the local Zig tarball
    python - "${zig_tarball}" "${zig_platform}" "${pkgver}" << 'PYEOF'
import sys
sys.path.insert(0, '.')
from make_wheels import write_ziglang_wheel, ZIG_PYTHON_PLATFORMS

zig_tarball, zig_platform, pkgver = sys.argv[1], sys.argv[2], sys.argv[3]

with open(zig_tarball, 'rb') as f:
    archive = f.read()

python_platform = ZIG_PYTHON_PLATFORMS[zig_platform]
write_ziglang_wheel('dist', version=pkgver, platform=python_platform, archive=archive)
print(f'Created wheel for {zig_platform}')
PYEOF
}

package() {
    cd "${srcdir}/zig-pypi"
    python -m installer --destdir="$pkgdir" dist/*.whl
}
