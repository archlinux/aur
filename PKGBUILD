# Maintainer:  Vitalii Kuzhdin <vitaliikuzhdin@gmail.com>

_pkgbase="interactsh"
_pkgname=(
  "${_pkgbase}-common"
  "${_pkgbase}-client"
  "${_pkgbase}-server"
)
pkgbase="${_pkgbase}-bin"
pkgname=(
  "${_pkgname[@]/%/-bin}"
)
pkgver=1.4.1
pkgrel=1
pkgdesc="OOB interaction gathering server and client library"
arch=(
  'aarch64'
  'armv7h'
  'i686'
  'x86_64'
)
url="https://github.com/projectdiscovery/${_pkgbase}"
license=(
  'MIT'
)
source_aarch64=(
  "${url}/releases/download/v${pkgver}/${_pkgbase}-client_${pkgver}_linux_arm64.zip"
  "${url}/releases/download/v${pkgver}/${_pkgbase}-server_${pkgver}_linux_arm64.zip"
)
source_armv7h=(
  "${url}/releases/download/v${pkgver}/${_pkgbase}-client_${pkgver}_linux_arm.zip"
  "${url}/releases/download/v${pkgver}/${_pkgbase}-server_${pkgver}_linux_arm.zip"
)
source_i686=(
  "${url}/releases/download/v${pkgver}/${_pkgbase}-client_${pkgver}_linux_386.zip"
  "${url}/releases/download/v${pkgver}/${_pkgbase}-server_${pkgver}_linux_386.zip"
)
source_x86_64=(
  "${url}/releases/download/v${pkgver}/${_pkgbase}-client_${pkgver}_linux_amd64.zip"
  "${url}/releases/download/v${pkgver}/${_pkgbase}-server_${pkgver}_linux_amd64.zip"  
)
sha256sums_aarch64=('53cb19b97fa39ffe152903f61ca0359a2a98b413e9d1d78250d604f0f4308579'
                    'e6113565860916c74ec038f48a7c75ed71922e7fb5029621bf9a4de3cdbbc97f')
sha256sums_armv7h=('596614ea8d55ce2c2fcffc142b328b7fbfca24e51b6e2e39602513b7571ab9a9'
                   'e130db13be61237164ed82da5cdd87be07ffc2d7f29050722c37929cbfba9948')
sha256sums_i686=('9b30809bd52b09c80a2df84c7dca629ef66bb7d12afe4a5753d685c1f24fbd0c'
                 'dc27c9d17ae1e057cf4ec96b2cdd424150e195159fc93781923244f540afcfea')
sha256sums_x86_64=('1b7e2f1c2f61b36b8d3ce9857f0f338ad7dba47c32274465c77e868bcbc5eeeb'
                   'b7dde5f294dc4ca5f3ec3d1b9dec5f3ad3939ea77a68e286909c014369f5115e')

package_interactsh-common-bin() {
  pkgdesc+=" (common files)"
  arch=(
    'any'
  )
  provides=(
    "${pkgname%-bin}=${pkgver}"
  )
  conflicts=(
    "${pkgname%-bin}"
  )

  cd "${srcdir}"
  install -vDm644 "README.md"  -t "${pkgdir}/usr/share/doc/${pkgbase}"
  install -vDm644 "LICENSE.md" -t "${pkgdir}/usr/share/licenses/${pkgbase}"
}

package_interactsh-client-bin() {
  pkgdesc+=" (client)"
  depends+=(
    "${_pkgbase}-common-bin>=${pkgver}"
  )
  provides=(
    "${pkgname%-bin}=${pkgver}"
  )
  conflicts=(
    "${pkgname%-bin}"
  )

  cd "${srcdir}"
  install -vDm755 "${pkgname%-bin}" "${pkgdir}/usr/bin/${pkgname%-bin}"
}

package_interactsh-server-bin() {
  pkgdesc+=" (server)"
  depends+=(
    "${_pkgbase}-common-bin>=${pkgver}"
  )
  provides=(
    "${pkgname%-bin}=${pkgver}"
  )
  conflicts=(
    "${pkgname%-bin}"
  )

  cd "${srcdir}"
  install -vDm755 "${pkgname%-bin}" "${pkgdir}/usr/bin/${pkgname%-bin}"
}
