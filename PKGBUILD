# Maintainer:  Vitalii Kuzhdin <vitaliikuzhdin@gmail.com>
# Contributor: xyzzy

_Name="Ryujinx"
_pkgname="${_Name,,}"
pkgname="${_pkgname}-bin"
pkgver=1.4.0
pkgrel=1
pkgdesc="Experimental Nintendo Switch Emulator written in C#"
arch=(
  'aarch64'
  'x86_64'
)
url="https://ryujinx.app"
_url="https://git.ryujinx.app/projects/Ryubing"
license=(
  'MIT'
)
depends=(
  'alsa-lib'
  'fontconfig'
  'glibc'
  'jack'
  'libgcc'
  'libpulse'
  'libstdc++'
  'libx11'
  'sh'
  'wayland'
)
provides=(
  "${_pkgname}"
)
conflicts=(
  "${_pkgname}"
)
options=(
  '!strip'
  '!debug'
)
_pkgsrc="${_pkgname}-${pkgver}"
source=(
  "${_pkgsrc}-README.md::${_url}/raw/tag/${pkgver}/README.md"
  "${_pkgsrc}-app.ryujinx.Ryujinx.desktop::${_url}/raw/tag/${pkgver}/distribution/linux/app.ryujinx.Ryujinx.desktop"
  "${_pkgsrc}-Logo.png::${_url}/raw/tag/${pkgver}/distribution/misc/Logo.png"
)
source_aarch64=(
  "${_url}/releases/download/${pkgver}/${_pkgsrc}-linux_arm64.tar.gz"
)
source_x86_64=(
  "${_url}/releases/download/${pkgver}/${_pkgsrc}-linux_x64.tar.gz"
)
sha256sums=('dce99dfbfc322c4b5b58562b3ca8f1403359698f838998a49b205b6d617120bd'
            '6a6aebc4761e006040ac8fd7267dfd8d21ffd56e44acaabc62702aa9336a4722'
            '8a0bcc38c24e3ea2d968232f2675e85155e4a84c382498a93627a2194b2edede')
sha256sums_aarch64=('f0b40fb79d26da586301babbe037a6637919cdc77a2500a4fe788d680a0b6f7d')
sha256sums_x86_64=('a1fba9f2036af5bb8550b92b8aeaf3e5aba3ff5cdab9438bc64236a19307eeb9')

prepare() {
  cd "${srcdir}"
  sed -e 's/.sh//g' \
      -i "${_pkgsrc}-app.ryujinx.Ryujinx.desktop"
}

package() {
  cd "${srcdir}"
  install -vDm644 "${_pkgsrc}-README.md" "${pkgdir}/usr/share/doc/${_pkgname}/README.md"
  install -vDm644 "${_pkgsrc}-app.ryujinx.Ryujinx.desktop" "${pkgdir}/usr/share/applications/app.ryujinx.Ryujinx.desktop"
  install -vDm644 "${_pkgsrc}-Logo.png" "${pkgdir}/usr/share/pixmaps/app.ryujinx.Ryujinx.png"

  cd "publish"
  install -vDm755 "${_Name}" "${pkgdir}/usr/lib/${_pkgname}/${_Name}"
  install -vDm755 "${_Name}.sh" "${pkgdir}/usr/lib/${_pkgname}/${_Name}.sh"

  install -vd "${pkgdir}/usr/bin"
  ln -vsf "/usr/lib/${_pkgname}/${_Name}" "${pkgdir}/usr/bin/${_Name}"

  find . -maxdepth 1 -type f \( -name '*lib*.so*' -o -name '*.dll*' \) -exec \
    cp -va --no-preserve=ownership "{}" "${pkgdir}/usr/lib/${_pkgname}" \;

  install -vDm644 "LICENSE.txt" "${pkgdir}/usr/share/licenses/${_pkgname}/LICENSE"

  cd "mime"
  install -vDm644 "${_Name}.xml" "${pkgdir}/usr/share/mime/packages/app.ryujinx.Ryujinx.xml"
}
