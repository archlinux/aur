# Maintainer : Nikolai Rodionov <allanger@badhouseplants.net>

_real_name=helm-git
pkgname=${_real_name}-plug
pkgver=1.5.2
pkgrel=1
pkgdesc="Helm Plugin - Install Helm Charts strait from Git repositories "
arch=('any')
url="https://github.com/aslafy-z/helm-git"
license=('MIT')
makedepends=('nodejs' 'npm')
source=("${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha512sums=('e5e001fe388726226bfe3221f6da58aeb436873b3dfcb9bba8a6edaf5edd3b8d2932289b7a95095409b9a6c7ddaa45f644ce9aa05655617eb4197b66d6df0608')
srcdir=${_real_name}-${pkgver}

package()
{
  cd "${_real_name}-${pkgver}"
  rm -rf tests
  install -Dm755 ./* -t "$pkgdir/usr/lib/helm/plugins/${_real_name##helm-}" 
}
