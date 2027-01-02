# Maintainer: luxcem <a@luxcem.fr>

pkgname=otf-manrope
pkgver=5
pkgrel=1
pkgdesc="Manrope V5 Font – modern geometric sans-serif"
url="https://www.shimmer.cloud/manrope"
license=("custom:Manrope-V5")
arch=("any")
install="${pkgname}.install"
source=("manrope-${pkgver}.zip::https://www.shimmer.cloud/assets/manrope/manrope.zip"
       "LICENSE.txt"
       "30-manrope-v5.conf")
sha256sums=('33f99585cd27c8589271f6790a825e7c832d1c657e142872df43c3a4d82606e0'
            '11223d795d4da68ce8d0674e9ed3a4b11e003b188546487af5771c5642959c9b'
            '39c1fec09b3297ba02a6993ff50d194a22a8424cfc0d8770584441bb0d75f76b')

package() {
  install -d "${pkgdir}"/usr/share/fonts/OTF
  install -m644 "${srcdir}"/desktop/*.otf "${pkgdir}"/usr/share/fonts/OTF/

  install -Dm644 30-manrope-v5.conf -t "${pkgdir}"/usr/share/fontconfig/conf.avail/
  install -d "${pkgdir}"/usr/share/fontconfig/conf.default
  ln -s ../conf.avail/30-manrope-v5.conf "${pkgdir}"/usr/share/fontconfig/conf.default/
    
  install -d "${pkgdir}/usr/share/licenses/${pkgname}/"
  install -Dm644 "LICENSE.txt" "${pkgdir}/usr/share/licenses/${pkgname}/"LICENCE
  
}
