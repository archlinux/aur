# Maintainer:  Vitalii Kuzhdin <vitaliikuzhdin@gmail.com>
# Contributor: Naoki Kanazawa <nk dot naoki912 at gmail dot com>

_pkgname="usacloud"
pkgname="${_pkgname}-bin"
pkgver=1.22.13
pkgrel=1
pkgdesc="CLI client for the Sakura Cloud"
arch=(
  'aarch64'
  'armv7h'
  'i686'
  'x86_64'
)
url="https://github.com/sacloud/${_pkgname}"
license=(
  'Apache-2.0'
)
provides=(
  "${_pkgname}"
)
conflicts=(
  "${_pkgname}"
)
_pkgsrc="${_pkgname}-${pkgver}"
source=(
  "${_pkgsrc}_SHA256SUMS::${url}/releases/download/v${pkgver}/${_pkgname}_SHA256SUMS"
  "${_pkgsrc}_SHA256SUMS.sig::${url}/releases/download/v${pkgver}/${_pkgname}_SHA256SUMS.sig"
)
source_aarch64=(
  "${_pkgsrc}_linux-arm64.zip::${url}/releases/download/v${pkgver}/${_pkgname}_linux-arm64.zip"
)
source_armv7h=(
  "${_pkgsrc}_linux-arm.zip::${url}/releases/download/v${pkgver}/${_pkgname}_linux-arm.zip"
)
source_i686=(
  "${_pkgsrc}_linux-386.zip::${url}/releases/download/v${pkgver}/${_pkgname}_linux-386.zip"
)
source_x86_64=(
  "${_pkgsrc}_linux-amd64.zip::${url}/releases/download/v${pkgver}/${_pkgname}_linux-amd64.zip"
)
sha256sums=('e6e28d54be3b2ac524d3dae26fcc7f7472235c4c8bd622a6953548024ec0c831'
            'SKIP')
sha256sums_aarch64=('1d858e50c88d98c3ada9746be8590412ccd82af23d053cac381784f47a1e6968')
sha256sums_armv7h=('72ecf8e79afaf21b896eb3985fd4575bf0a49f0cbb7709d4a065fe65d740f2db')
sha256sums_i686=('8b4bba1b2483d1ac62c668fc9f3b6ef92cb820856f786dbd99dc53be350dd5d3')
sha256sums_x86_64=('f1287fb88d31710680d13a5c1aa92c0529c7b6c677808d14032bf7901e12fbe8')
validpgpkeys=(
  'E37EC0B895A9AC27DC4919AB96CEB4B93D86849D' # Usacloud <yamamoto.febc@gmail.com> (https://raw.githubusercontent.com/yamamoto-febc/usacloud/f523cbbd36f46d3ba169941bce80fc9ce74152c2/repos/GPG-KEY-usacloud)
)

verify() {
  sed "s|${_pkgname}_|${_pkgsrc}_|g" "${_pkgsrc}_SHA256SUMS" |
    sha256sum --ignore-missing --check
}

prepare() {
  cd "${srcdir}"
  chmod +x ./"${_pkgname}"
  mkdir -p "completions"
}

build() {
  cd "${srcdir}"
  for _sh in bash fish zsh powershell; do
    ./"${_pkgname}" completion "${_sh}" > "completions/${_pkgname}.${_sh}"
  done
}

package() {
  cd "${srcdir}"
  install -vDm755 "${_pkgname}"  "${pkgdir}/usr/bin/${_pkgname}"
  install -vDm644 "CHANGELOG.md" "${pkgdir}/usr/share/doc/${pkgname}/CHANGELOG.md"
  install -vDm644 "README.md"    "${pkgdir}/usr/share/doc/${_pkgname}/README.md"
  install -vDm644 "LICENSE.txt"  "${pkgdir}/usr/share/licenses/${_pkgname}/LICENSE"

  cd "completions"
  install -vDm644 "${_pkgname}.bash"       "${pkgdir}/usr/share/bash-completion/completions/${_pkgname}"
  install -vDm644 "${_pkgname}.fish"       "${pkgdir}/usr/share/fish/vendor_completions.d/${_pkgname}.fish"
  install -vDm644 "${_pkgname}.powershell" "${pkgdir}/usr/share/powershell/Modules/${_pkgname}/${_pkgname}.ps1"
  install -vDm644 "${_pkgname}.zsh"        "${pkgdir}/usr/share/zsh/site-functions/_${_pkgname}"
}
