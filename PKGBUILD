# Maintainer: k1f0 <archlinux at k1f0.mozmail.com>

case "$CARCH" in
  x86_64)
    _garch="x86_64"
    _sha256sums='582a330cd8b014676be8d31d02b9ed1310a7016461fc8e158813181192bb54b7'
    ;;
  aarch64)
    _garch="arm64"
    _sha256sums='b782dd7b702a1d0abbbca5e37cadcfc35a870bafea777e447806bf4367acc0cc'
    ;;
esac

pkgname=eosctl
pkgver=0.23.4
pkgrel=1
pkgdesc='Software for managing eos cloud.'
depends=('bash-completion')
arch=('x86_64' 'aarch64')
url='https://github.com/eoscloud/cli'
source=("${pkgname}-${pkgver}::https://github.com/eoscloud/cli/releases/download/v${pkgver}/eosctl_Linux_${_garch}.tar.gz")
sha256sums=("$_sha256sums")
options=(!debug !lto)

package() {
  cd "${srcdir}"

  install -Dm755 eosctl "${pkgdir}/usr/bin/eosctl"
  install -Dm644 completions/eosctl.bash "${pkgdir}/usr/share/bash-completion/completions/eosctl"
  install -Dm644 completions/eosctl.zsh "${pkgdir}/usr/share/zsh/vendor-completions/_eosctl"
}
