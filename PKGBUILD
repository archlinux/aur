# Maintainer: lucas007 <lucaszhou007@163.com>

# -bin variant: installs the prebuilt PyPI wheel of
# prometheus_fastapi_instrumentator. The plain
# python-prometheus-fastapi-instrumentator name on AUR is an orphan stuck at
# 7.0.0-2 (OOD since 2025-02-15; adoption request rejected 2026-12), so this
# package owns the '-bin' name, provides the real one for dependents (the
# vLLM stack requires >=8.0.0) and replaces the orphan on existing installs.
# Upstream 8.x also relicensed Apache-2.0 -> ISC and dropped the FastAPI
# dependency (Starlette-only middleware), hence the license/deps difference
# vs. the old 7.0.0 package.
pkgname=python-prometheus-fastapi-instrumentator-bin
_name=prometheus_fastapi_instrumentator
pkgver=8.1.1
pkgrel=1
pkgdesc='A configurable and modular Prometheus Instrumentator for your FastAPI (prebuilt PyPI wheel)'
arch=('any')
url='https://github.com/trallnag/prometheus-fastapi-instrumentator'
license=('ISC')
# From the wheel METADATA: prometheus-client>=0.8.0,<1.0.0 and
# starlette>=1.0.0,<2.0.0 (python-prometheus_client is the Arch spelling).
depends=('python' 'python-starlette' 'python-prometheus_client')
# fastapi is NOT declared upstream in 8.x: instrumentation.py guards the
# import with importlib.util.find_spec('fastapi') and falls back to the
# plain Starlette path, so it is only needed for FastAPI-specific routing.
optdepends=('python-fastapi: FastAPI-specific route registration (auto-detected at runtime)')
provides=("python-prometheus-fastapi-instrumentator=$pkgver")
conflicts=('python-prometheus-fastapi-instrumentator')
replaces=('python-prometheus-fastapi-instrumentator')
makedepends=('python-installer')
source=("${_name}-${pkgver}-py3-none-any.whl::https://files.pythonhosted.org/packages/2d/8d/6a099b319a1a78757ff4dba153c68cc67a4059a81dc2b1adb37e3af418f0/prometheus_fastapi_instrumentator-8.1.1-py3-none-any.whl")
sha512sums=('10a93b52f80398ea1dac331c03c67ef094de55b31e84f33aaee04133cc3ccfe50c145b709016f46cd81d18607d7fec21dad896f2a99617ce5305373e5ad79a4d')

package() {
  cd "$srcdir"
  python -m installer --destdir="$pkgdir" "${_name}-${pkgver}-py3-none-any.whl"
  # ISC is not in namcap's common-license list: ship the upstream license
  # file bundled in the wheel's dist-info explicitly.
  _sitelib="$(python -c 'import sysconfig; print(sysconfig.get_path("purelib"))')"
  install -Dm644 \
    "${pkgdir}${_sitelib}/${_name}-${pkgver}.dist-info/licenses/LICENSE" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
