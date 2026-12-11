# Maintainer: Adrian Petrescu <adrian@apetre.sc>
# Contributor: algebro <algebro@tuta.io>

pkgname=lizzie
pkgver=0.7.4
pkgrel=3
pkgdesc="Analysis interface for Leela Zero"
arch=('any')
url="https://github.com/featurecat/lizzie"
license=('GPL-3.0-or-later')
depends=('bash' 'java-runtime' 'leela-zero')
makedepends=('maven')
source=("$pkgname-$pkgver.tar.gz::https://github.com/featurecat/lizzie/archive/${pkgver}.tar.gz"
        'lizzie.sh'
        'lizzie.desktop')
sha256sums=('9c984ebe6c44f5b4798c3396dabd337f335a91c5eca890bd03f6abef974e4c91'
            '1812e49fd066a9a8a1ef59607b35dd72d47cbc6b2f85280d3f76c67196477da6'
            'b36a950ea984459fbb931ce2beb0aed9f6aafded97ceff70a8a734b19554a802')

build() {
  cd $pkgname-$pkgver

  # No check(): upstream's pom.xml unconditionally skips its tests
  mvn -B package -Dmaven.repo.local="$srcdir"/m2
}

package() {
  install -Dm644 "$pkgname-$pkgver"/target/lizzie-"$pkgver"-shaded.jar "$pkgdir"/usr/share/java/"$pkgname"/"$pkgname".jar
  install -Dm755 "$pkgname".sh "$pkgdir"/usr/bin/"$pkgname"
  install -Dm644 "$pkgname".desktop "$pkgdir"/usr/share/applications/"$pkgname".desktop
}
