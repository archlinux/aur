# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=dtctl-bin
pkgver=0.51.0
pkgrel=1
pkgdesc="Manage Dynatrace platform resources from the command line"
arch=('x86_64' 'aarch64')
url="https://github.com/Dynatrace/dtctl"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/dtctl_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/dtctl_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('6eda9ae70b1990731efdc20e210b3c916b4bece9a6c55c8083623a096b720841')
sha256sums_aarch64=('d6776b54e28e3c0c4df3cfd6a824e273d5496d4fa542c49ac1057eb50932dc45')

package() {
  install -Dm755 "dtctl" "${pkgdir}/usr/bin/dtctl"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
  install -Dm644 "completions/dtctl.bash" "${pkgdir}/usr/share/bash-completion/completions/dtctl"
  install -Dm644 "completions/dtctl.fish" "${pkgdir}/usr/share/fish/vendor_completions.d/dtctl.fish"
  install -Dm644 "completions/dtctl.zsh" "${pkgdir}/usr/share/zsh/site-functions/_dtctl"
}
