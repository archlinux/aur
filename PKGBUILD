# Maintainer: Smoolak <smoolak@gmail.com>

pkgname=python-egl-probe
pkgver=1.0.2
pkgrel=1
pkgdesc="Discover NVIDIA devices through EGL"
arch=('x86_64')
url="https://github.com/StanfordVL/egl_probe"
license=('MIT')
depends=(python glibc libglvnd)
makedepends=(cmake python-build python-installer python-setuptools python-wheel)
checkdepends=(mesa)
# The release differs from this upstream revision only in setup.py's version.
_commit=3ddf90db69264de2c621af567bfc557849126cff
source=("$pkgname-$_commit.tar.gz::$url/archive/$_commit.tar.gz")
sha256sums=('13524237ff0d98689a47009129cb964a1fb299ee1e7d3fb96397968ce067fe10')

prepare() {
    cd "egl_probe-$_commit"
    sed -i "s/version='1.0.1'/version='$pkgver'/" setup.py
    # Keep CMake intermediates out of the wheel.
    sed -i '/^    ext_modules=/d; /^    cmdclass=/d; s/include_package_data=True/include_package_data=False/' setup.py
}

build() {
    cd "egl_probe-$_commit"
    cmake -S egl_probe -B build-native -DCMAKE_POLICY_VERSION_MINIMUM=3.5 -DCMAKE_BUILD_TYPE=None
    cmake --build build-native
    python -m build --wheel --no-isolation
}

check() {
    cd "egl_probe-$_commit"
    build-native/query_devices | grep -Eq '^[0-9]+$'
}

package() {
    cd "egl_probe-$_commit"
    python -m installer --destdir="$pkgdir" dist/*.whl
    local site=$(python -c 'import sysconfig; print(sysconfig.get_path("purelib"))')
    install -Dm755 -t "$pkgdir$site/egl_probe/build" build-native/{query_devices,test_device}
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
