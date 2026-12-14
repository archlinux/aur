# Maintainer:  Vitalii Kuzhdin <vitaliikuzhdin@gmail.com>

_pkgname="dstask"
pkgname="${_pkgname}-bin"
pkgver=1.3.0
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
sha256sums=('c60bbf6c943b9709e69315de0625bc0d55e1205b3337cf67e4b2104f47af0fc6'
            'f1630544f9da6d125967a9224cee919b686a7b2b3ea37d7ecbfa8216b2837534')
sha256sums_armv7h=('c2279a9b28928ce8fd5562e5aad33a1f94db967d628048cb16337231defb5393'
                   '4c67ca36fa5e6eae93446b643a9fb3a7a865b009af4c6c8941710c868f5a6bd2')
sha256sums_x86_64=('95fb8f38089c40b017c8a281c6783a4ab2d341640be285b7244f947c85420850'
                   '6bc491a827e1c918bd340c3a6003a46d094665733163c6890381084198d7371c')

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
