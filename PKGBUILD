# Maintainer: John Lane <archlinux at jelmail dot com>

pkgname=aws-ssm-tools-git
pkgver=v2.2.1
pkgrel=2
pkgdesc="Tools for AWS Systems Manager: ec2-session ecs-session ec2-ssh ssm-tunnel ssm-port-forward"
url="https://github.com/mludvig/aws-ssm-tools"
depends=('python'
         'python-boto3'
         'python-botocore'
         'python-packaging'
         'python-pexpect'
         'python-simple-term-menu'
         'python-tabulate')
makedepends=('git' 'python-build' 'python-installer' 'python-hatchling')
optdepends=('aws-session-manager-plugin: required to start SSM sessions')
license=('Apache-2.0')
arch=('any')
source=("git+https://github.com/mludvig/aws-ssm-tools.git#tag=$pkgver")
sha512sums=('SKIP')

pkgver() {
  cd "$srcdir/aws-ssm-tools"
  git describe --tags --abbrev=7 | sed 's/\([^-]*-g\)/r\1/;s/-/./g'
}

build() {
  cd "$srcdir/aws-ssm-tools"
  python -m build --wheel --no-isolation
}

package() {
  cd "$srcdir/aws-ssm-tools"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
