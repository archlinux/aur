# Maintainer:  Vitalii Kuzhdin <vitaliikuzhdin@gmail.com>

_pkgbase="godot-dev"
_pkgname=(
  "${_pkgbase}"
  "${_pkgbase/godot/godot-mono}"
)
pkgbase="${_pkgbase}-bin"
pkgname=(
  "${_pkgname[@]/%/-bin}"
)
pkgver=4.9alpha1
# 1. replace alpha with dev
# 2. replace text with -text
# 3. add -stable if not present
_pkgver="$(printf '%s\n' "${pkgver}" | sed -E 's/alpha/dev/; s/^([0-9.]*)([a-z].*)$/\1-\2/; /-/!s/$/-stable/')"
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
sha256sums=('f1bcfa5f59b7d4d6cbd2269e325b2b46241258dd846f9a5a9b08df83238e0019')
sha256sums_aarch64=('96eb69118c985faed239958e64d0b1cfd2945c1dbac22109f23e01d0af281681'
                    'bcccf661551c33da6e5a5a5010babb3346cdfbf1b64a7a797ef7c2f828bd0dfb')
sha256sums_armv7h=('635d0d375081957ff36422e127bdb469e3cdfd533fb296fcf3dbf4202794b600'
                   'b73b19845ffe37fc5aa936ec133ee4c3aebe0827b464348fd35cb9770edfa0a0')
sha256sums_i686=('21d90fcb14dd323ad23f154b4f037cfde123d2a189ab9c6adaec0b732f6b0f3e'
                 'e8bd25b78fdeac97b21bc1911ff250317fa64ff547ece81ed2db9aa03482a0b6')
sha256sums_x86_64=('46ed61d4329511c70ffb6650bf76b9f88ced59153422d1b5e77bc152daa5101d'
                   'ee010295f0334194ba8f2c9e75167996ca304c3470bad5e51efab3e8feae90fa')
sha512sums=('92b425d9886f739a5093744bf3285019a773139fec27c97767168756f93085b9275040da03e018bc40c8ad4ff7620e38b9201606fbc9a374070bb52d840c1359')
sha512sums_aarch64=('6c430b3530ff67fbc63c58f3363230da6612180a8fcd25945f3816d631042c8261de59cc2f3b1f491f83108621c1ef8fd8b8db2af701546b028e0d9f0440ba0c'
                    '43bdb2b1bbe7e95d74e2109c8d422e88c77221f86fffc5f01725802d3a0275cf6309579787ad0c64bfd5c8032966c1145e7894e43a584015247ce40a68b9193f')
sha512sums_armv7h=('c4695ee1eefcb638193a08ebde81b41ff89799070414b72f5fa1f867c312b7e1baf986982092b17e4cbe860c57da993457ccfc18fd934c9dcbb51db3e47a8a4e'
                   '1e62f99265fd117d4921cb135ae914434d3aee91d318c9e474e0bed2ddda8d7bfad740f15101ece1970539e88b744e701596917383588175de84f4d17cd28621')
sha512sums_i686=('b1af992c36175abf638435412d03cc7764892d3889cb121593421c93d03de7ce4960e36a5c72dff883e8adb1a52033f8ae3d131eb877a166660afc75fe5d7b9b'
                 'a1de99b43efb4f58a86b148d674abd977488f15467593394a979072b43ae63192bfd630ce098b159047889891e5804ff450b29ae1b8c438636cb84837e8f956c')
sha512sums_x86_64=('55d05b2edc6300a82a64ed1aecc7d5b4c06c0f67690ae6ae6e2ada2591409fb5cc05588737261fa988bca1e6ea5ffbb1cf5da75b5e7918556fb8a016a98f122d'
                   'eeb9a1a458380a0337773907917a08e4bab4334c97d432a27a48362ff751b113025acd31f4d52ecd3d9490113d5e37ddaac097dc74fa098d6589a6d894651519')

prepare() {
  cd "${srcdir}/${_pkgsrc}/misc/dist/linux"
  cp -f "org.godotengine.Godot.desktop" "org.godotengine.Godot-dev.desktop"
  cp -f "org.godotengine.Godot.desktop" "org.godotengine.Godot-mono-dev.desktop"

  desktop-file-edit --set-key="Exec" --set-value="godot-dev %f" "org.godotengine.Godot-dev.desktop"
  desktop-file-edit --set-key="Exec" --set-value="godot-mono-dev %f" "org.godotengine.Godot-mono-dev.desktop"

  desktop-file-edit --set-icon="godot-dev" "org.godotengine.Godot-dev.desktop"
  desktop-file-edit --set-icon="godot-mono-dev" "org.godotengine.Godot-mono-dev.desktop"

  desktop-file-edit --set-name="Godot Engine (dev)" "org.godotengine.Godot-dev.desktop"
  desktop-file-edit --set-name="Godot Engine Mono (dev)" "org.godotengine.Godot-mono-dev.desktop"

  # MIME info fix, ref FS#77810
  sed -i 's,xmlns="https://specifications.freedesktop.org/shared-mime-info-spec",xmlns="http://www.freedesktop.org/standards/shared-mime-info",g' \
    "org.godotengine.Godot.xml"
}

package_godot-dev-bin() {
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
  install -vDm644 "org.godotengine.Godot-dev.desktop" "${pkgdir}/usr/share/applications/org.godotengine.Godot-dev.desktop"
  install -vDm644 "org.godotengine.Godot.xml" "${pkgdir}/usr/share/metainfo/org.godotengine.Godot-dev.xml"

  install -vd "${pkgdir}/usr/bin"
  ln -vsf "/usr/lib/${_pkgbase}/${source_artifact%.zip}" "${pkgdir}/usr/bin/${pkgname%-bin}"
}

package_godot-mono-dev-bin() {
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
  install -vDm644 "org.godotengine.Godot-mono-dev.desktop" "${pkgdir}/usr/share/applications/org.godotengine.Godot-mono-dev.desktop"
  install -vDm644 "org.godotengine.Godot.xml" "${pkgdir}/usr/share/metainfo/org.godotengine.Godot-mono-dev.xml"

  install -vd "${pkgdir}/usr/bin"
  # mhm
  local source_artifact_fix="${source_artifact%.zip}"
  ln -vsf "/usr/lib/${_pkgbase}/${source_artifact_fix/linux_/linux.}" "${pkgdir}/usr/bin/${pkgname%-bin}"
}
