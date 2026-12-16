# Maintainer: Carlos Aznarán <caznaranl@uni.pe>
_base=clawpack
pkgname=python-${_base}
pkgdesc="Finite volume methods for hyperbolic conservation laws"
pkgver=5.15.0
pkgrel=1
arch=(x86_64)
url="https://www.${_base}.org"
license=(BSD-3-Clause)
depends=(python-matplotlib)
makedepends=(python-build python-installer meson-python python-wheel gcc-fortran git)
optdepends=('petsc: for petclaw support'
  'python-scipy: for euler support')
source=(${_base}-${pkgver}::git+https://github.com/${_base}/${_base}.git#tag=v${pkgver}
  github.com-clawpack-amrclaw::git+https://github.com/${_base}/amrclaw.git#commit=bef0eab4117076601ac9fdd8cdadb78f2526828d
  github.com-clawpack-classic::git+https://github.com/${_base}/classic.git#commit=deaf640eb89408aee8db1d8b266a5cfbc99936ed
  github.com-clawpack-clawutil::git+https://github.com/${_base}/clawutil.git#commit=b08a01dd8f2aa0c7cbad5aa903cf6636421308cf
  github.com-clawpack-geoclaw::git+https://github.com/${_base}/geoclaw.git#commit=8d69d2fa7691e91a4d7202509e5b341178c3561b
  github.com-clawpack-pyclaw::git+https://github.com/${_base}/pyclaw.git#commit=29da59553a0c8ecec6192365437c03822bb63072
  github.com-clawpack-riemann::git+https://github.com/${_base}/riemann.git#commit=cfe3e061b363dbdd82e24b6a6cd975edb215311b
  github.com-clawpack-visclaw::git+https://github.com/${_base}/visclaw.git#commit=76b77d6c21de293d7ce590c5f41befdadd554042)
sha512sums=('09c3bb9be31ca30110a7540e12ba8fc707ace5f7f6d5e80e3266d74588017651b5a0fcfa11e2e405e6141a92cb1e62913afdad9a6257942e4025876801be72f1'
            'ba49300c5c55c770eb15348632e9128930f230c10054e3045a9059314f50af745fca38f190432878dc901cd25f2d9841333a6f73139c151e87ea319db5c1e5c6'
            'c0c0b9b79d8852a5644ce4e737572b8e45a747ebcb55a59a152f3d791479821dcb23c5d01ff2f50d0af2a238282fc91e9e21c4241737f33738cff42340de5257'
            'da0544591812f889f2a084c86daea7ec22ef2f03933014059d3e6bc63419f86011c0fa29cfac7075081a1fde19312e28b58ca4334dfc9a4a37d5f9e9cad0d578'
            'd05ed5cbe730ced5c9c61d80ec1b0a27b80b963878cc14d3b0df3a6efded5eaac0b5546a64fa7f172334e2b7a2f0df6c538bed84f42d4760ee3c0376b0bc6214'
            '8fc49a700f343b495589b8130e474bdaf6b13a192443bb242dac136a8553a2c4c0eeacf3821e63124759589408155d9192b6c84861db7162fd4b22bd5b48a48b'
            '6887768400df626348352f732d0e5e91e8548b38ae0093cb88996a63b2626ea38d4c8dda7bf4e97d46cbec8c02510c8033abc9f78e81a7a32b6506aae3732cc8'
            '7a8d0bc86a57912fbccf43d7f9da5e558394de96ab65ae0a912d022278a45830951ab7e02682b7c23282280b7f975574167a71b7480272308e1105e4a0d73c92')

prepare() {
  cd ${_base}-${pkgver}
  sed -i 's/..\//https:\/\/github.com\/clawpack\//' .gitmodules
  git submodule init
  git config submodule.third_party/amrclaw.url "${srcdir}/github.com-clawpack-amrclaw"
  git config submodule.third_party/classic.url "${srcdir}/github.com-clawpack-classic"
  git config submodule.third_party/clawutil.url "${srcdir}/github.com-clawpack-clawutil"
  git config submodule.third_party/geoclaw.url "${srcdir}/github.com-clawpack-geoclaw"
  git config submodule.third_party/pyclaw.url "${srcdir}/github.com-clawpack-pyclaw"
  git config submodule.third_party/riemann.url "${srcdir}/github.com-clawpack-riemann"
  git config submodule.third_party/visclaw.url "${srcdir}/github.com-clawpack-visclaw"
  git -c protocol.file.allow=always submodule update
}

build() {
  cd ${_base}-${pkgver}
  python -m build --wheel --skip-dependency-check --no-isolation
}

package() {
  cd ${_base}-${pkgver}
  PYTHONPYCACHEPREFIX="${PWD}/.cache/cpython/" python -m installer --prefix=/usr --destdir="${pkgdir}" dist/*.whl
  # install tutorials
  install -d ${pkgdir}/usr/share/${pkgname}/amrclaw
  install -d ${pkgdir}/usr/share/${pkgname}/classic
  install -d ${pkgdir}/usr/share/${pkgname}/clawutil
  install -d ${pkgdir}/usr/share/${pkgname}/geoclaw
  cp -r ${srcdir}/github.com-clawpack-amrclaw/examples ${pkgdir}/usr/share/${pkgname}/amrclaw
  cp -r ${srcdir}/github.com-clawpack-classic/examples ${pkgdir}/usr/share/${pkgname}/classic
  cp -r ${srcdir}/github.com-clawpack-clawutil/examples ${pkgdir}/usr/share/${pkgname}/clawutil
  cp -r ${srcdir}/github.com-clawpack-geoclaw/examples ${pkgdir}/usr/share/${pkgname}/geoclaw
  install -Dm 644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
