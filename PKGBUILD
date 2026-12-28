# Maintainer: FisherC <18218461270@163.com>

pkgbase=copt
pkgname=('copt' 'python-coptpy')
pkgver=9.0.1
pkgrel=2
pkgdesc="A mathematical optimization solver for large-scale optimization problems"
arch=('x86_64')
options=('!strip')
url="https://www.shanshu.ai/copt"
license=('custom:COPT-EULA')
makedepends=('python')
source=("https://pub.shanshu.ai/download/copt/${pkgver}/linux64/CardinalOptimizer-${pkgver}-lnx64.tar.gz")
sha256sums=('d2314e13c453d7250afbfaa08ca50b3cbb3e52c3327676205cd79527c6e5e928')

package_copt() {
  depends=('glibc' 'libstdc++')

  install -d "$pkgdir/usr/bin" "$pkgdir/usr/lib" "$pkgdir/usr/include/copt" \
    "$pkgdir/usr/share/doc/$pkgname" "$pkgdir/usr/share/licenses/$pkgname"

  install -m755 "$srcdir/copt90/bin/"* "$pkgdir/usr/bin/"
  install -m755 "$srcdir/copt90/lib/"*.so "$pkgdir/usr/lib/"
  cp -a --no-preserve=ownership "$srcdir/copt90/include/." "$pkgdir/usr/include/copt/"
  cp -a --no-preserve=ownership "$srcdir/copt90/docs/." "$srcdir/copt90/examples" "$pkgdir/usr/share/doc/$pkgname/"
  install -m644 "$srcdir/copt90/release-notes.txt" "$pkgdir/usr/share/doc/$pkgname/"
  cp -a --no-preserve=ownership "$srcdir/copt90/licenses/." "$pkgdir/usr/share/licenses/$pkgname/"
  install -m644 "$srcdir/copt90"/copt-eula_*.pdf "$pkgdir/usr/share/licenses/$pkgname/"
}

package_python-coptpy() {
  pkgdesc="Python interface for the Cardinal Optimizer (COPT)"
  depends=('copt' 'glibc' 'python')

  local _pyver _pysite
  _pyver=$(python -c 'import sys; print(f"{sys.version_info.major}{sys.version_info.minor}")')
  _pysite=$(python -c 'import sysconfig; print(sysconfig.get_path("purelib"))')

  install -d "$pkgdir$_pysite/coptpy" "$pkgdir/usr/share/licenses/$pkgname"

  cp -a --no-preserve=ownership "$srcdir/copt90/lib/python/$_pyver/coptpy/." "$pkgdir$_pysite/coptpy/"
  # libcopt_python.so is byte-identical to libcopt_cpp.so provided by the copt package.
  ln -s ../../../libcopt_cpp.so "$pkgdir$_pysite/coptpy/libcopt_python.so"
  cp -a --no-preserve=ownership "$srcdir/copt90/licenses/." "$pkgdir/usr/share/licenses/$pkgname/"
  install -m644 "$srcdir/copt90"/copt-eula_*.pdf "$pkgdir/usr/share/licenses/$pkgname/"
}
