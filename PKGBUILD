# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=paastacode-bin
pkgver=0.3.0beta.4
_pkgver=${pkgver/beta/-beta}
pkgrel=1
pkgdesc="Persian coding agent for the terminal and the browser, based on OpenCode"
arch=('x86_64' 'aarch64')
url="https://github.com/Paasta-Cloud/PaastaCode"
license=('MIT' 'Apache-2.0' 'BSD-3-Clause' 'CC-BY-4.0' 'OFL-1.1' 'LicenseRef-YekanBakh')
depends=('glibc' 'libgcc' 'libstdc++' 'sh')
optdepends=('git: repository panel and cloning over HTTPS or SSH'
            'xdg-utils: open the web interface in the default browser')
provides=('paastacode')
conflicts=('paastacode')
options=('!strip' '!debug')
source_x86_64=("${url}/releases/download/v${_pkgver}/PaastaCode-${_pkgver}-linux-x64.tar.gz")
source_aarch64=("${url}/releases/download/v${_pkgver}/PaastaCode-${_pkgver}-linux-arm64.tar.gz")
sha256sums_x86_64=('99c37fe3111a2caab55491a346d639cd75cee3ec185374b9b7f4449b3ec1e294')
sha256sums_aarch64=('6770c17faf53ed3492892bcac718766e21d3cae113ced4af813c9a9a2473e056')

package() {
  local _src="PaastaCode-${_pkgver}-linux-x64"
  [[ "$CARCH" == aarch64 ]] && _src="PaastaCode-${_pkgver}-linux-arm64"

  install -d "${pkgdir}/opt/paastacode" "${pkgdir}/usr/bin"
  cp -r --no-preserve=ownership "${_src}"/. "${pkgdir}/opt/paastacode/"

  # The launcher finds its files through its own path, so a symlink would break it.
  printf '#!/bin/sh\nexec /opt/paastacode/paastacode "$@"\n' > "${pkgdir}/usr/bin/paastacode"
  chmod 755 "${pkgdir}/usr/bin/paastacode"

  install -Dm644 "${_src}/client/LICENSE" "${_src}/client/OPENCODE_LICENSE" "${_src}/client/THIRD_PARTY_NOTICES.md" \
    -t "${pkgdir}/usr/share/licenses/${pkgname}/"
  cp -r --no-preserve=ownership "${_src}/client/licenses"/. "${pkgdir}/usr/share/licenses/${pkgname}/"
}
