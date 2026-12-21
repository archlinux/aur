# Maintainer: Jguer <pkgbuilds at jguer.space>
pkgname="yay-bin"
pkgver=13.1.1
pkgrel=1
pkgdesc="Yet another yogurt. Pacman wrapper and AUR helper written in go. Pre-compiled."
arch=('x86_64' 'aarch64' 'armv7h')
url="https://github.com/Jguer/yay"
license=('GPL-3.0-or-later')
depends=(
  'pacman>6.1'
  'git'
)
optdepends=(
  'sudo: privilege elevation'
  'doas: privilege elevation'
)
provides=("yay=${pkgver}")
conflicts=('yay')

source_x86_64=("https://github.com/Jguer/yay/releases/download/v${pkgver}/${pkgname/-bin/}_${pkgver}_x86_64.tar.gz")
source_aarch64=("https://github.com/Jguer/yay/releases/download/v${pkgver}/${pkgname/-bin/}_${pkgver}_aarch64.tar.gz")
source_armv7h=("https://github.com/Jguer/yay/releases/download/v${pkgver}/${pkgname/-bin/}_${pkgver}_armv7h.tar.gz")

sha256sums_x86_64=('1b3f9049ce9482bcace58d8612e906afc1cd7fd7c9852d4546f5e3227862c8da')
sha256sums_aarch64=('c180429bb96ec68b4ef82b2562594eb8190fc2279493d6b24681d4b5121e8d07')
sha256sums_armv7h=('8ba7565e324f94fe985f2ba0a9cf156c742a93964be1c55a59c2b162c00c52bd')

package() {
  _output="${srcdir}/${pkgname/-bin/}_${pkgver}_${CARCH}"
  install -Dm755 "${_output}/${pkgname/-bin/}" "${pkgdir}/usr/bin/${pkgname/-bin/}"
  install -Dm644 "${_output}/yay.8" "${pkgdir}/usr/share/man/man8/yay.8"

  # Shell autocompletion script
  install -Dm644 "${_output}/bash" "${pkgdir}/usr/share/bash-completion/completions/yay"
  install -Dm644 "${_output}/zsh" "${pkgdir}/usr/share/zsh/site-functions/_yay"
  install -Dm644 "${_output}/fish" "${pkgdir}/usr/share/fish/vendor_completions.d/yay.fish"

  for _mo in "${_output}"/*.mo; do
    [ -e "$_mo" ] || continue
    _lang="${_mo##*/}"
    _lang="${_lang%.mo}"
    install -Dm644 "$_mo" "${pkgdir}/usr/share/locale/${_lang}/LC_MESSAGES/yay.mo"
  done
}
