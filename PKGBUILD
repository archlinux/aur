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
pkgver=4.8rc3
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
sha256sums=('e30431512bfbb9767e7fee9753629850831264f42e979e83514ebd324ac0f906')
sha256sums_aarch64=('8c8db942b794c177eb719f539b9599c082ea751c8367be8d4a93831ff0915a83'
                    'd73a8c565801f79c160389559127e52179301072854dc0b9b80e94e317a8fb3c')
sha256sums_armv7h=('d82125e1e3aaaf1035779bbee73671f069e8d53391bcab43659b444f77c6f68a'
                   '76a5fc7c21a8be86b4d55933d3c7ab1448f15658264219872496d42b1de08e31')
sha256sums_i686=('c8d9c7cf42ba62784586262d5ff9c98b84ea0265cd594510497964557c45ebf5'
                 '374cbfbcf79b6b9c24196005d69b1b1e5b0f9a830f0e50466f79ef1ff5cdaeb2')
sha256sums_x86_64=('4282972a954e6e7f332247455d9c1a6e12a1f319ad73a4e908969e5173876f0a'
                   '1e193e9f87f9f21a889ddc52e57957f485297f6a5f10c7d72fc84e99981dbcd9')
sha512sums=('fe1bd463239efc0e4b82fb6dd339e9f2224633d88b8b44332f2db41671aabfab87bfd2ffd66e7373e1c6422633d773781f8555279860f979565dc92324bcd38e')
sha512sums_aarch64=('7157d1dfc268f4349055bb802a2a59f4dbb1e659722a9ae66951a5806cf93ac7a72cb8254604a175449c14aaa9a85c06a5bd8801dc0d823e4ddf8c8e17bfdefb'
                    'a19f5eee24d0f84bcab762291ada61c162faa386b322ba3b5ef3769c86e2a5945d885f227e743f5f64c7a378f83fde50740e950f68b418f8a55bd81fccaf835a')
sha512sums_armv7h=('de9d24682e0f7137f056539bbba428eebf5f2fb71a843aa21cf9eaf9b3769169d4f6197efa4377172acf129104a24e6880162ae5539588fc02119ea8992b00cb'
                   '3e9ab13e3313286590a60c0a8cf1879c2e762a08f6f87e69d376bea9c5a7a06c42fea7933da61e72d59b3b899652f5c7e4fac4c13e124ecfa75494e9d8a667c9')
sha512sums_i686=('cb9030c3e0e7118737f3d0bff1ef2dcdef1af8d83e6b0541803ca710bbca264a00e24a00a7f0ca5f9af3d2e0cc4fb84f3abd36f97aed3ff1371e373508bc4467'
                 '95e5fe999aca2b4582f2929c1337b164ea379d074d0f2cebaf29c15408a8f3ce46e59f06dfa7da986d9a20bb2ab926b40c1ccc71cc7dce11d78225c108b59bc9')
sha512sums_x86_64=('3f4326cf094576107a5d08d68de5fcc6fdf6c044d79c87c0fb4a0571515a054bd1cce3a239e8c0d1d3bdf851a91d5e8f6bb08f08de7fb2c67a51bbc791b6d5df'
                   '0e9c95c07bc2f77e24dc51f530b93fd59ac3c919c0551801cc2aee13a99ce4d1dbfa52f55f151c27f5c6fa8aa8c5d09aaa3e3f594a9815666eafc21b842c0382')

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
