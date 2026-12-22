# Maintainer: Bieito "bieito" <>
# Contributor: Sandy Carter "bwrsandman" <>

pkgname=nsight-graphics
# version and "code" from https://developer.nvidia.com/tools-downloads#?search=NVIDIA%20Nsight%20Graphics
pkgver=2026.4.1
_vercode=26327
_pkgver=${pkgver//\./_}
pkgrel=1
pkgdesc="Standalone application for the debugging and profiling of graphics applications"
arch=(x86_64)
url="https://developer.nvidia.com/nsight-graphics"
license=("custom")
# dependencies from https://docs.nvidia.com/nsight-graphics/InstallationGuide/index.html#linux-installation-and-setup
depends=(
  "glibc"
  "libxcb"
  "xcb-util-cursor" "xcb-util-wm" "xcb-util-image" "xcb-util-keysyms" "xcb-util-renderutil" "xcb-util" "libxext" "libxkbcommon-x11" "libxrender"
)
optdepends=(
  "libvulkan.so" "libzstd.so" 
)
source=("NVIDIA_Nsight_Graphics_${pkgver}.run::https://developer.nvidia.com/downloads/assets/tools/secure/nsight-graphics/${_pkgver}/linux_x64/NVIDIA_Nsight_Graphics_${pkgver}.${_vercode}-linux_x64.run"
        "ngfx-ui.png::https://developer.download.nvidia.com/images/nvidia-nsight-graphics-icon-gbp-shaded-128.png"
        "${pkgname}.desktop")
sha512sums=('52747e3d452afb73c3fa0404b9733855f1ce4504101537291e4f5cd5487bc9b3b3f4b9a07f28796027b60e67d26cdbaca62c733d9303a63c2a9004f8fcf8c9be'
            '81d9682fb9b190698418fd110d02f6f32776a9b013600152b3241b9811194a7ec18bb3d8e823b1f3f857e7ff12a4b3a1801b8cd886f7677f4adf451440e52639'
            '5db24d90129e9c9998c2246c0848c91f0ae64333f536d90533b724a6053c2f1efcb8c862d470fac946ed72855eb5086e543e611f6445c68c1d95105bbcdc0c96')
options=('!debug')

prepare() {
  sh "NVIDIA_Nsight_Graphics_${pkgver}.run" --nox11 --target "${srcdir}" --noexec
}

package() {
  # Run installation script from NVIDIA
  "${srcdir}/install-linux.pl" -noprompt -targetpath="${pkgdir}/opt/${pkgname}"

  # Installation script creates a subdirectory "NVIDIA-Nsight-Graphics-<major ver>.<minor ver>" inside <targetpath>
  # Create link to that subdirectory so that other resources can point to /opt/nsight-graphics/latest/
  local _nv_subdir="NVIDIA-Nsight-Graphics-${pkgver%.*}"
  ln -s "${_nv_subdir}" "${pkgdir}/opt/${pkgname}/latest"

  install -dm755 "${pkgdir}/usr/bin"
  ln -s "/opt/${pkgname}/latest/host/linux-desktop-nomad-x64/ngfx" "${pkgdir}/usr/bin"
  ln -s "/opt/${pkgname}/latest/host/linux-desktop-nomad-x64/ngfx-ui" "${pkgdir}/usr/bin"

  # Install icon and desktop entry
  install -Dm644 -t "${pkgdir}/opt/${pkgname}/latest/host/linux-desktop-nomad-x64" "${srcdir}/ngfx-ui.png"
  install -Dt "${pkgdir}/usr/share/applications" "${srcdir}/${pkgname}.desktop"

  # Licenses
  mkdir -p "${pkgdir}/usr/share/licenses/${pkgname}"
  ln -s "/opt/${pkgname}/latest/EULA.txt" "${pkgdir}/usr/share/licenses/${pkgname}/EULA.txt"
}

# vim:set ts=2 sw=2 et:
