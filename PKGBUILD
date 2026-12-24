# Maintainer: MajorX234 <majorx234@googlemail.com>

pkgname=sail-agent-sandbox
_pkgname=sail
pkgver=0.84.20
pkgrel=1
pkgdesc='Isolated development environments for AI coding agents'
arch=('x86_64' 'aarch64')
url='https://standardapplied.com/products/sail/'
license=('MIT')
depends=('jdk25-graalvm-bin' 'incus' 'podman' 'apt')
makedepends=('maven' 'git' 'jdk25-graalvm-bin')
source=("git+https://github.com/standardapplied/sail.git#tag=v$pkgver" "arch_support.patch")
sha512sums=('b65249e5685ab8c8b5d53c15b857f11b56c65f6827c387db1266c7dddcec693bd0a07efeefcaa194fd643eaff103c9df202fe85fc17b99fc59dd27313937db79'
            'f39135deba458f711c26f4f7d34109ff21ae9cd51eb4cbd935fbe43a3d80735c0858047dab91b20e25be4a915e3d645181ca307a43ced8f8bfad7344f8bc05cf')

prepare() {
  cd ${srcdir}/${_pkgname}
  patch -Np1 -i ${srcdir}/arch_support.patch
}

build() {
  cd $_pkgname

  # won't need the user to change the java version with archlinux-java
  export JAVA_HOME=/usr/lib/jvm/java-25-graalvm/
  mvn -Pnative -DskipTests clean package 
}

package() {
  cd $_pkgname

  install -Dm 755  sail-infra/target/sail "$pkgdir/usr/bin/sail" 
  install -Dm 644 -t "$pkgdir/usr/share/doc/$pkgname/" README.md
  install -Dm 644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"

  chmod +x "$pkgdir/usr/bin/$_pkgname"
}
