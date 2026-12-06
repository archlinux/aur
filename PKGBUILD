# Maintainer:  Vitalii Kuzhdin <vitaliikuzhdin@gmail.com>
# Contributor: Nova Bürky <novadragon.space>
# Contributor: Thomas Perraut <https://github.com/tperraut/>

_pkgbase="godot-rc"
_pkgname=(
  "${_pkgbase}"
  "${_pkgbase/godot/godot-mono}"
)
pkgbase="${_pkgbase}-bin"
pkgname=(
  "${_pkgname[@]/%/-bin}"
)
pkgver=4.8rc2
# 1. replace text with -text
# 2. add -stable if not present
_pkgver="$(printf '%s\n' "${pkgver}" | sed -E 's/^([0-9.]*)([a-z].*)$/\1-\2/; /-/!s/$/-stable/')"
pkgrel=1
pkgdesc="Advanced cross-platform 2D and 3D game engine"
arch=(
  'aarch64'
  'armv7h'
  'i686'
  'x86_64'
)
url="https://godotengine.org"
_url="https://github.com/godotengine/godot-builds"
license=(
  'MIT'
)
makedepends=(
  'desktop-file-utils'
)
_pkgsrc="godot-${_pkgver}"
source=(
  "${_url}/releases/download/${_pkgver}/${_pkgsrc}.tar.xz"
)
source_aarch64=(
  "${_url}/releases/download/${_pkgver}/Godot_v${_pkgver}_linux.arm64.zip"
  "${_url}/releases/download/${_pkgver}/Godot_v${_pkgver}_mono_linux_arm64.zip"
)
source_armv7h=(
  "${_url}/releases/download/${_pkgver}/Godot_v${_pkgver}_linux.arm32.zip"
  "${_url}/releases/download/${_pkgver}/Godot_v${_pkgver}_mono_linux_arm32.zip"
)
source_i686=(
  "${_url}/releases/download/${_pkgver}/Godot_v${_pkgver}_linux.x86_32.zip"
  "${_url}/releases/download/${_pkgver}/Godot_v${_pkgver}_mono_linux_x86_32.zip"
)
source_x86_64=(
  "${_url}/releases/download/${_pkgver}/Godot_v${_pkgver}_linux.x86_64.zip"
  "${_url}/releases/download/${_pkgver}/Godot_v${_pkgver}_mono_linux_x86_64.zip"
)
# https://github.com/godotengine/godot-builds/tree/main/releases
sha256sums=('430489912bfabb27080ded0e2cfed32c9192f417b4010f4ee917df45da493c64')
sha256sums_aarch64=('7f9ef605364f422022fc7e75823d79bea62a601994e5b8cf91c77d9a8b120108'
                    '7a67e8770c864e8482b1888b0d683cd2775620a2c7b5047636d75adb5167a2cc')
sha256sums_armv7h=('2d981637d33a5916b440d70d0b2b34b7228d3fa9d47f32c1a787a1cc1ae4ce2c'
                   'a5d99e3ae6c344d5492cd944119d82206fdde54a55ced54dc504e322988448aa')
sha256sums_i686=('7080fc8c10a6342068f79c69444c0e28671e346b3d4932ad15e65e3861b98b9b'
                 'bb05c188981411eda2c3e33fcd120dbd278b434e596266bc520bcbf5d980be74')
sha256sums_x86_64=('5789eb2899e6b3a2e12a84ce4c7b7d176e5bdff079c2f20df028cb32c6ed4cbd'
                   'f36f003f1754a4a501084d647f81b6a8a9298610f5caddad80ec0b083e6b3a6c')
sha512sums=('363a673aff2f0fb3b0218a46f98563b97adadaba12239c4f4cb4dded3defd9d8d1d00edf3d06c83d22214a75806d0997195e8ffbe4be872ba8f91fe1203e7bb3')
sha512sums_aarch64=('380d76a4c3cc00a975aa15c5413ea65913d89b004aaee0e5a6d4ea242dbec52b62581b7f844643e29eedae0d9957f82150fe3ce1aa4bc47f502d8b202b7c0f0c'
                    '02ccd3e2bae55651cd0906ba4b8f7e420f0ff75b52cb94102bfbb65400f3db0a6c898375d5cf1ccadbd939b1e31deaacdf882b59daa46925b52a84f9205cad55')
sha512sums_armv7h=('8c8693e3f2fa24d190235be8d4e115d27cc88d0ce30843c44b89dcf90893dd19e66f4b218eeefa9c4a030b4be5b94d7fc1dd0d8bb0acdea90ed99cd4d4ee4d7c'
                   'e68ad1461c63ad962e8a8c8f016139ea6363b117e1c636269b3e4a0076e7b289970f64da2f156f4899df37bf9059d187ae71a8de4e0638ee9c36d870d934cad9')
sha512sums_i686=('24360dc3e4092e721a47e3ba76178aec9d74d51feabe9e614b216678c9dc3688ecaf4375a5e035c6f2ef9f69492bc6ba40560b9642c665545087bde104b4eb8f'
                 'f5dabb5dcffc9d76ea29d16f2ee41f6b009bb0f603c837a30ea484e11adfea2e33b3a25f8defa7ae0ffc13b4925b9876949bcceefa069dc7cd6c7c10538df938')
sha512sums_x86_64=('1f1ec6b7e20b77a9600094bf91477e1a6010f90a1db41606543ef735d54ea08f5b87573ed150836e42b8788d34fa0425fcaf60ed5e5b3aba927be945bccc4e66'
                   '901ff9bd812f41ec5110b587260e91f969de132de7810b50a2c5e971696ba15aa14e3661b4f0361747f7d3488445e7f6c51cecca7848125fffa897bd9896eecb')

prepare() {
  cd "${srcdir}/${_pkgsrc}/misc/dist/linux"
  cp -f "org.godotengine.Godot.desktop" "org.godotengine.Godot-rc.desktop"
  cp -f "org.godotengine.Godot.desktop" "org.godotengine.Godot-mono-rc.desktop"

  desktop-file-edit --set-key="Exec" --set-value="godot-rc %f" "org.godotengine.Godot-rc.desktop"
  desktop-file-edit --set-key="Exec" --set-value="godot-mono-rc %f" "org.godotengine.Godot-mono-rc.desktop"

  desktop-file-edit --set-icon="godot-rc" "org.godotengine.Godot-rc.desktop"
  desktop-file-edit --set-icon="godot-mono-rc" "org.godotengine.Godot-mono-rc.desktop"

  desktop-file-edit --set-name="Godot Engine (RC)" "org.godotengine.Godot-rc.desktop"
  desktop-file-edit --set-name="Godot Engine Mono (RC)" "org.godotengine.Godot-mono-rc.desktop"

  # MIME info fix, ref FS#77810
  sed -i 's,xmlns="https://specifications.freedesktop.org/shared-mime-info-spec",xmlns="http://www.freedesktop.org/standards/shared-mime-info",g' \
    "org.godotengine.Godot.xml"
}

package_godot-rc-bin() {
  depends=(
    'glibc'
  )
  provides=(
    "${pkgname%-bin}=${pkgver}"
  )
  conflicts=(
    "${pkgname%-bin}"
  )

  local source_array="source_${CARCH}[0]"
  local source_url="${!source_array}"
  local source_artifact="${source_url##*/}"

  cd "${srcdir}"
  install -vDm755 "${source_artifact%.zip}" -t "${pkgdir}/usr/lib/${_pkgbase}"

  cd "${srcdir}/${_pkgsrc}"
  install -vDm644 "README.md" "${pkgdir}/usr/share/doc/${pkgname%-bin}/README.md"
  install -vDm644 "LICENSE.txt" "${pkgdir}/usr/share/licenses/${pkgname%-bin}/LICENSE.txt"

  cd "${srcdir}/${_pkgsrc}/misc/logo"
  install -vDm644 "icon.svg" "${pkgdir}/usr/share/pixmaps/${pkgname%-bin}.svg"

  cd "${srcdir}/${_pkgsrc}/misc/dist/linux"
  install -vDm644 "godot.6" "${pkgdir}/usr/share/man/man6/${pkgname%-bin}.6"
  install -vDm644 "org.godotengine.Godot-rc.desktop" "${pkgdir}/usr/share/applications/org.godotengine.Godot-rc.desktop"
  install -vDm644 "org.godotengine.Godot.xml" "${pkgdir}/usr/share/metainfo/org.godotengine.Godot-rc.xml"

  install -vd "${pkgdir}/usr/bin"
  ln -vsf "/usr/lib/${_pkgbase}/${source_artifact%.zip}" "${pkgdir}/usr/bin/${pkgname%-bin}"
}

package_godot-mono-rc-bin() {
  depends=(
    'glibc'
    'dotnet-sdk'
  )
  provides=(
    "${pkgname%-bin}=${pkgver}"
  )
  conflicts=(
    "${pkgname%-bin}"
  )

  local source_array="source_${CARCH}[1]"
  local source_url="${!source_array}"
  local source_artifact="${source_url##*/}"

  cd "${srcdir}"
  install -vd "${pkgdir}/usr/lib/${_pkgbase}"
  cp -aT --no-preserve=ownership "${source_artifact%.zip}" "${pkgdir}/usr/lib/${_pkgbase}"

  cd "${srcdir}/${_pkgsrc}"
  install -vDm644 "README.md" "${pkgdir}/usr/share/doc/${pkgname%-bin}/README.md"
  install -vDm644 "LICENSE.txt" "${pkgdir}/usr/share/licenses/${pkgname%-bin}/LICENSE.txt"

  cd "${srcdir}/${_pkgsrc}/misc/logo"
  install -vDm644 "icon.svg" "${pkgdir}/usr/share/pixmaps/${pkgname%-bin}.svg"

  cd "${srcdir}/${_pkgsrc}/misc/dist/linux"
  install -vDm644 "godot.6" "${pkgdir}/usr/share/man/man6/${pkgname%-bin}.6"
  install -vDm644 "org.godotengine.Godot-mono-rc.desktop" "${pkgdir}/usr/share/applications/org.godotengine.Godot-mono-rc.desktop"
  install -vDm644 "org.godotengine.Godot.xml" "${pkgdir}/usr/share/metainfo/org.godotengine.Godot-mono-rc.xml"

  install -vd "${pkgdir}/usr/bin"
  # mhm
  local source_artifact_fix="${source_artifact%.zip}"
  ln -vsf "/usr/lib/${_pkgbase}/${source_artifact_fix/linux_/linux.}" "${pkgdir}/usr/bin/${pkgname%-bin}"
}
