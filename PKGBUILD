# Maintainer: Felipe BF <fprgw32 at gmail dot com>
# Contributor: Javier Tia <floss@jetm.me>

_name=ytcui
pkgname="${_name}-bin"
pkgver=5.0.5
pkgrel=1
pkgdesc='A lightweight terminal-based YouTube client written in C++ (binary version)'
arch=('x86_64')
url="https://github.com/MilkmanAbi/${_name}"
license=('MIT')
provides=("${_name}")
conflicts=("${_name}" "${_name}-git")
depends=('yt-dlp' 'ncurses' 'mpv' 'curl' 'libsixel')
optdepends=('chafa: thumbnail rendering on non-sixel terminals')

source=(
  "https://raw.githubusercontent.com/MilkmanAbi/${_name}/v${pkgver}/LICENSE"
)
source_x86_64=(
  "${_name}.tar.gz::$url/releases/download/v${pkgver}/ytcui-v${pkgver}-linux-x86_64.tar.gz"
)

b2sums=('6c3346838a75ea0cec398cb1f6c7490dace08ea08430adefa19a65a13bd05ffd30bbc970921181bb5d48433bf41a98530c09f045c36b8590d4d7ec8084d358f5')
b2sums_x86_64=('b779e950aed78a93592f3144630019572ee8f085b80ea43b2c6b38e6392b8f40ef841b45cf3297f97eb24201dc72ff930f02d1003a6d9190fa91fbfd8fbd362c')

package() {
  cd "${srcdir}"

  install -Dm755 -t "${pkgdir}/usr/lib/${_name}" "${_name}"
  install -Dm755 -t "${pkgdir}/usr/lib/${_name}" "${_name}-we"

  install -dm755 "${pkgdir}/usr/bin"

  ln -s "/usr/lib/${_name}/${_name}" "${pkgdir}/usr/bin/${_name}" 
  ln -s "/usr/lib/${_name}/${_name}-we" "${pkgdir}/usr/bin"

  install -dm755 "${pkgdir}/usr/lib/${_name}/vendor"

  cp -r vendor/* "${pkgdir}/usr/lib/${_name}/vendor"
  find "${pkgdir}/usr/lib/${_name}/vendor" -type f -exec chmod 644 {} \;
  
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

# vim:set ts=2 sw=2 et:
