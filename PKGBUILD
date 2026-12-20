# Maintainer: MajorX234 <majorx234@googlemail.com>

pkgname=sail-agent-sandbox
_pkgname=sail
pkgver=0.84.17
pkgrel=2
pkgdesc='Isolated development environments for AI coding agents'
arch=('x86_64' 'aarch64')
url='https://standardapplied.com/products/sail/'
license=('MIT')
depends=('jdk25-graalvm-bin')
makedepends=('maven' 'git' 'jdk25-graalvm-bin')
source=("git+https://github.com/standardapplied/sail.git#tag=v$pkgver")
sha512sums=('610495a24af25137dee7e8b597e30c1791815f296b39083e8c7c43745acedff179726fd3d0f5c736c6bd6d00d89a1d813b5cd6dd56cdacabb6221eeb7731df59')

build() {
  cd $_pkgname

  mvn -Pnative -DskipTests clean package 
}

package() {
  cd $_pkgname

  install -Dm 755  sail-infra/target/sail "$pkgdir/usr/bin/sail" 
  install -Dm 644 -t "$pkgdir/usr/share/doc/$pkgname/" README.md
  install -Dm 644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"

  chmod +x "$pkgdir/usr/bin/$_pkgname"
}
