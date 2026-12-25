# Maintainer: Mohamed Amine Zghal (medaminezghal) <medaminezghal at outlook dot com>

_name=livekit-blingfire
pkgname=python-$_name
pkgver=1.1.0
_livekit_agents_ver=1.3.7
_blingfire_commit=18e9a19e586095fb60d629fa850fb610d5bca605
pkgrel=4
pkgdesc='BlingFire bindings for livekit-agents.'
arch=('x86_64' 'aarch64')
_repo='https://github.com/livekit/agents'
url="$_repo/tree/main/livekit-plugins/livekit-blingfire"
license=('Apache-2.0')
depends=('python' 'glibc' 'libgcc' 'libstdc++')
makedepends=('python-setuptools' 'pybind11' 'cmake' 'python-build' 'python-installer' 'python-wheel')
source=("$_repo/archive/refs/tags/${_name//-blingfire/-agents}@$_livekit_agents_ver.tar.gz"
        "https://github.com/microsoft/BlingFire/archive/$_blingfire_commit.tar.gz")
sha256sums=('46795cb9023ac6b5abaa351ab518420aeab29d91a941fa2285f2600c4e7fd05e'
            'ddb215aa37b987c21c6ee5a6fc0777f18a49ce0e9800e06a0b2158b5ec42e62d')

prepare() {
  cd "$srcdir"/agents-${_name//-blingfire/-agents}-$_livekit_agents_ver/livekit-plugins/$_name
  # Use the pinned BlingFire source instead of a git clone at build time
  sed -i "/^include(FetchContent)/a set(FETCHCONTENT_SOURCE_DIR_BLINGFIRE \"$srcdir/BlingFire-$_blingfire_commit\")" CMakeLists.txt
}

build() {
  cd "$srcdir"/agents-${_name//-blingfire/-agents}-$_livekit_agents_ver/livekit-plugins/$_name
  python -m build --wheel --no-isolation
}

package() {
  cd "$srcdir"/agents-${_name//-blingfire/-agents}-$_livekit_agents_ver/livekit-plugins/$_name
  python -m installer --destdir="$pkgdir" dist/*.whl
}
