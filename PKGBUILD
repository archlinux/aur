# Maintainer: Smoolak <smoolak@gmail.com>

pkgname=ideep
pkgver=0.0.20261030.g788fed8
pkgrel=1
pkgdesc='C++ interface to oneDNN for PyTorch'
arch=(any)
url=https://github.com/intel/ideep
license=(MIT)
depends=(onednn)
source=('ideep-0.0.20261030.g788fed8.tar.gz::https://github.com/intel/ideep/archive/788fed8c794f1e934b1c2330b69de3fed3905bec.tar.gz')
sha256sums=(fdfcdc96c366cf69d4d27686f7d814573bf4eec8f77c1dae25ac0df7dce62f4e)

prepare() {
  # oneDNN no longer includes the assert macro indirectly.
  sed -i '1i#include <cassert>' ideep-*/include/ideep/tensor.hpp
  mv ideep-788fed8c794f1e934b1c2330b69de3fed3905bec source
}

check() {
  c++ -Isource/include -std=c++17 -x c++ - -o tensor -ldnnl <<'CPP'
#include <ideep_pin_singletons.hpp>
int main() {
 ideep::tensor x({2,3},ideep::tensor::data_type::f32,ideep::tensor::format_tag::ab);
 return x.get_nelems()!=6 || !x.get_data_handle();
}
CPP
./tensor
}

package() {
  install -d "$pkgdir/usr/include"
  cp -r source/include/ideep source/include/*.hpp "$pkgdir/usr/include/"
  install -Dm644 source/LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
