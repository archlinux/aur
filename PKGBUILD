# Maintainer: sitiyou <sitiyou7@gmail.com>

pkgname=python-asslayer
_pkgname=asslayer
pkgver=0.2.1
pkgrel=1
pkgdesc="Wayland desktop overlay for ASS subtitles and libplacebo shader Hooks"
arch=('x86_64')
url="https://github.com/sitiyou/asslayer"
license=('GPL-3.0-only')
depends=(
  'python>=3.14'
  'gcc-libs'
  'glibc'
  'wayland'
  'vulkan-driver'
  'vulkan-icd-loader'
  'libplacebo>=6.338'
  'libass'
  'fontconfig'
)
makedepends=(
  'meson'
  'meson-python'
  'ninja'
  'python-build'
  'python-installer'
  'python-wheel'
  'pybind11'
  'vulkan-headers'
  'shaderc'
)
source=("https://files.pythonhosted.org/packages/source/a/$_pkgname/$_pkgname-$pkgver.tar.gz")
sha256sums=('7a24ef0d4ae4cc4db459464bf1d78f01c907cb96d2f783c574f80f24b8e87cb3')

build() {
  cd "$_pkgname-$pkgver"
  python -m build --wheel --no-isolation
}

package() {
  cd "$_pkgname-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
}
