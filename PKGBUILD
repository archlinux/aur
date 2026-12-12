# Maintainer:  Vitalii Kuzhdin <vitaliikuzhdin@gmail.com>

_pkgname="dstask"
pkgname="${_pkgname}-bin"
pkgver=1.2.0
pkgrel=1
pkgdesc="A terminal-based TODO manager with git-based sync + markdown notes per task"
arch=(
  'armv7h'
  'x86_64'
)
url="https://calbryant.uk/blog/dstask-a-taskwarrior-alternative"
_url="https://github.com/naggie/${_pkgname}"
license=(
  'MIT'
)
depends=(
  'git'
)
provides=(
  "${_pkgname}"
)
conflicts=(
  "${_pkgname}"
)
_pkgsrc="${_pkgname}-${pkgver}"
source=(
  "${_pkgsrc}-README.md::${_url}/raw/refs/tags/v${pkgver}/README.md"
  "${_pkgsrc}-LICENSE::${_url}/raw/refs/tags/v${pkgver}/LICENSE"
)
source_armv7h=(
  "${_pkgname}-${pkgver}-armv7h::${_url}/releases/download/v${pkgver}/${_pkgname}-linux-arm5"
  "${_pkgname}-import-${pkgver}-armv7h::${_url}/releases/download/v${pkgver}/${_pkgname}-import-linux-arm5"
)
source_x86_64=(
  "${_pkgname}-${pkgver}-x86_64::${_url}/releases/download/v${pkgver}/${_pkgname}-linux-amd64"
  "${_pkgname}-import-${pkgver}-x86_64::${_url}/releases/download/v${pkgver}/${_pkgname}-import-linux-amd64"
)
sha256sums=('b2300c934b32ab9c982652d8c39f87bcd9f13b6949327ef2d5b0cb19dff16ba4'
            'f1630544f9da6d125967a9224cee919b686a7b2b3ea37d7ecbfa8216b2837534')
sha256sums_armv7h=('a178f3cdea63a2840dc4b975fd7a80d990b76a1689f3e2e79d033535c4399621'
                   '31c4811aa89585453d9a8fc1198bb97d05ef19a72b9a41cd65fe85a827a033af')
sha256sums_x86_64=('3ea101cae753e8b9ebb58e770a402e87ddf9b3f4b8a7ec282db09a7cd92d92ce'
                   'dcfabc8d77e0122ed311763d8fc39823d81f25ef59544e4c5686214813fdd000')

prepare() {
  cd "${srcdir}"
  mkdir -p "completions"
  chmod +x ./"${_pkgname}-${pkgver}-${CARCH}"
}

build() {
  cd "${srcdir}"
  for _sh in bash fish zsh; do
    ./"${_pkgname}-${pkgver}-${CARCH}" "${_sh}-completion" > "completions/${_pkgname}.${_sh}"
  done
}

package() {
  cd "${srcdir}"
  install -vDm755 "${_pkgname}-${pkgver}-${CARCH}"        "${pkgdir}/usr/bin/${_pkgname}"
  install -vDm755 "${_pkgname}-import-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/${_pkgname}-import"
  install -vDm644 "${_pkgsrc}-README.md" "${pkgdir}/usr/share/doc/${_pkgname}/README.md"
  install -vDm644 "${_pkgsrc}-LICENSE"   "${pkgdir}/usr/share/licenses/${_pkgname}/LICENSE"

  cd "completions"
  install -vDm644 "${_pkgname}.bash" "${pkgdir}/usr/share/bash-completion/completions/${_pkgname}"
  install -vDm644 "${_pkgname}.fish" "${pkgdir}/usr/share/fish/vendor_completions.d/${_pkgname}.fish"
  install -vDm644 "${_pkgname}.zsh"  "${pkgdir}/usr/share/zsh/site-functions/_${_pkgname}"
}
