# Maintainer: Albert Vaca <albertvaka@gmail.com>

pkgname=coapres
pkgver=1.2.1
pkgrel=3
pkgdesc="A real-time puzzle game about ants trying to reach their food"
arch=('i686' 'x86_64')
url="http://sourceforge.net/projects/coapres/"
license=("GPL3")
depends=('jre8-openjdk')
source=(http://downloads.sourceforge.net/project/coapres/v$pkgver/Coapres.zip
        coapres.desktop
        coapres.png
        coapres)
sha256sums=('9a19510df6f7507bca488977d38e5652049a2c3038d8a7997c9054ac93a8e058'
            'a3944d30c89017d5fd543fe9068d914b8d973626ea7680f76e177dd1f82f4362'
            '6c7cf790790b4288b1533d2113adc1ad63063843e0d14d603c7295faec14ea70'
            '7b9c224e934dca97cb7c44227b538ba468072b0516eb0d72225c5a65db718e82')

build() {
    true
}

package(){
  install -D -m644 coapres.png $pkgdir/usr/share/pixmaps/coapres.png
  install -D -m755 coapres.desktop $pkgdir/usr/share/applications/coapres.desktop
  install -D -m755 coapres $pkgdir/usr/bin/coapres

  rm Coapres/*.txt
  rm -r Coapres/res/.svn
  rm -r Coapres/res/audios/.svn
  rm -r Coapres/res/audios/sounds/.svn
  rm -r Coapres/res/audios/musics/.svn
  rm -r Coapres/res/font_sheet_infos/.svn
  rm -r Coapres/res/images/.svn
  rm -r Coapres/res/tutorial/.svn
  rm -r Coapres/res/map/.svn
  rm -r Coapres/res/txt/.svn
  mv Coapres $pkgdir/usr/share/coapres
}
