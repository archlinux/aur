# Maintainer: Kaleb <vitor.guttler@edu.pucrs.br>
pkgname=terraform-local
pkgver=0.27.0
pkgrel=1
pkgdesc="Thin wrapper script to run Terraform against LocalStack"
arch=('any')
url="https://github.com/localstack/terraform-local"
license=('Apache-2.0')
depends=('python' 'python-localstack-client' 'python-hcl2>=8' 'python-packaging')
optdepends=('terraform: to run terraform commands')
makedepends=('python-build' 'python-installer' 'python-wheel' 'python-setuptools')
source=("$pkgname-$pkgver.tar.gz::https://files.pythonhosted.org/packages/50/64/3b861b38e6b3a88f8ed176390bbb804cd790a48dde86cd8468112e48f713/terraform_local-$pkgver.tar.gz")
sha256sums=('0f6786aa1205ed07a23427b96b89cb9bac73859a495528d7ff0327400569bf4e')

build() {
    cd "terraform_local-$pkgver"
    python -m build --wheel --no-isolation
}

package() {
    cd "terraform_local-$pkgver"
    python -m installer --destdir="$pkgdir" dist/*.whl
    
    # Install license
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
