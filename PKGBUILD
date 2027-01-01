# Maintainer: Andreas Hemmerle <andreas dot hemmerle at gmail dot com>
# Contributor: Daniel Pielmeier <billie at gentoo dot org>

# shellcheck disable=SC2148,SC2034,SC2154

pkgname=vdr-channeleditor
pkgver=1.9.2.1
pkgrel=3
pkgdesc='Editor for VDR channels.conf (written in Java)'
_workdir="${pkgname#*-}"
arch=('any')
license=('GPL2')
url='https://sites.google.com/site/reniershomepage/channeleditor'
depends=('java-runtime')
makedepends=('ant' 'dos2unix' 'gendesk')
source=("${pkgname}-${pkgver}.tar.gz::https://sourceforge.net/projects/channeleditor/files/channeleditor/1.9.2/channeleditor_${pkgver}_src.tar.gz/download"
        "build.xml"
        "messages.properties.patch"
        "messages_en.properties.patch"
        "channel-property-regex.patch"
        "deprecated-wrapper-constructors.patch"
        "icon.svg"
        "start.sh")
sha256sums=('590ef8daa83244833136f317fc5599c7d998a186ee4f76c9953e4546605435d8'
            'a6612f9c5395d6c581965f60c24e2ceb56436e1cff1a366f851a6b270c901ff8'
            '3759fc5a5f8784593015fcc47ab6466fbb40d7110d3dc9e3eeca32b3186a6d42'
            '60543cc1571a4194fa662ad1a62c88529c977f0c50a0f1d114730d063cd48fef'
            '9b2968d668ed80edebc97bdbd0c3480e08dd44a1f4f941cd4a282764cb2d6fa3'
            '4ad2378f909e58e155ba4b9711b43874ea35871beaf05bb810d35344ea46227f'
            '9b4dd712c93fab7ed923116eca9e9dfbfc5330ab1c148ad3c4f31f82d0e40cd3'
            '93ff4f608e75a5f493881fd75831ebaf410fa1f1cfd2bc200847d961403caa6b')


prepare() {
  cd "${srcdir}" || exit 1

  # desktop icon and start script
  gendesk -n -f --pkgname "${pkgname}" --pkgdesc "${pkgdesc}" --name "Channeleditor for VDR" --icon "${pkgname}" --categories "AudioVideo;Utility" --custom "Name[de]=Kanaleditor für VDR"
  sed -i '/StartupNotify/d' "${pkgname}.desktop"
  echo -e "#!/bin/sh\njava -jar /usr/share/java/${pkgname}/${pkgname}.jar" > "${pkgname}.sh"

  cd "${_workdir}" || exit 1

  #localisation changes
  patch "src/java/de/renier/vdr/channel/editor/messages.properties" --input="../messages.properties.patch"
  patch "src/java/de/renier/vdr/channel/editor/messages_en.properties" --input="../messages_en.properties.patch"
  patch -p1 -i "../channel-property-regex.patch"
  patch -p1 -i "../deprecated-wrapper-constructors.patch"

  # move files out of build and remove stuff not needed in the package
  mv -f build/* ./
  rm -f src/java/org/javalobby/icons/{README,COPYRIGHT}

  # convert CRLF to LF
  dos2unix MANIFEST.MF

  # add ant 'build.xml'
  ln -fs ../build.xml build.xml
}


build() {
  cd "${srcdir}/${_workdir}" || exit 1
  ant build -Dmanifest.mainclass="$(sed -n "s/^Main-Class: \([^ ]\+\).*/\1/p" "MANIFEST.MF")"
}


package () {
  install -Dm644 "${srcdir}/${_workdir}/dist/${pkgname}.jar" "${pkgdir}/usr/share/java/${pkgname}/${pkgname}.jar"
  install -Dm755 "start.sh" "${pkgdir}/usr/bin/${pkgname}"
  install -Dm644 "${srcdir}/icon.svg" "${pkgdir}/usr/share/pixmaps/${pkgname}.svg"
  install -Dm644 "${srcdir}/{$pkgname}.desktop" "${pkgdir}/usr/share/applications/${pkgname}.desktop"
}
