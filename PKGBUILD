# Maintainer: ZJLIN <zjin841126@gmail.com>
# Contributor: Guoyi Zhang <guoyizhang at malacology dot net>

pkgname=trimmomatic
_pkgname=Trimmomatic
pkgver=0.42
pkgrel=4
pkgdesc='A flexible read trimming tool for Illumina NGS data'
arch=('any')
url="http://www.usadellab.org/cms/?page=trimmomatic"
license=('GPL-3.0-or-later')
depends=('java-runtime>=25')
makedepends=('java-environment>=25' 'maven' 'git')
source=("${pkgname}-${pkgver}::git+https://github.com/usadellab/Trimmomatic.git#tag=v${pkgver}"
        "${pkgname}"
        )
md5sums=('15f6ec4211322e63019081fe7fd4bdd0'
         'b562e6057f4dfc372275038fbbb574a8')

build() {
  cd "${pkgname}-${pkgver}"
      for jvm in /usr/lib/jvm/java-*-openjdk; do
        ver=${jvm#/usr/lib/jvm/java-}
        ver=${ver%-openjdk}
        if [ "$ver" -ge 25 ] 2>/dev/null && [ -x "$jvm/bin/javac" ]; then
          export JAVA_HOME="$jvm"
          export PATH="${JAVA_HOME}/bin:${PATH}"
        fi
      done
  mvn clean package
}
package() {
  install -Dm 755 ${srcdir}/${pkgname}-${pkgver}/target/${pkgname}-${pkgver}.jar ${pkgdir}/usr/share/java/${pkgname}/${pkgname}.jar
  install -Dm 755 ${srcdir}/${pkgname} -t  ${pkgdir}/usr/bin

  mkdir -p ${pkgdir}/usr/share/${pkgname}/adapters
  install -Dm 755 -t ${pkgdir}/usr/share/${pkgname}/adapters ${srcdir}/${pkgname}-${pkgver}/adapters/*
}
