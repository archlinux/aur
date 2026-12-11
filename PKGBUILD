# Maintainer: Matthias Puchstein <matthias at puchstein dot lu>

pkgname=meta-xr-simulator-bin
_pkgname=meta-xr-simulator
_debver='207.0.0.0.123~alpha.12'
# Upstream's ~alpha.12 as alpha12, so vercmp sorts it below the final 207.0.0.0.123.
pkgver=207.0.0.0.123alpha12
pkgrel=1
pkgdesc='Meta XR Simulator for Linux (unsupported alpha): an OpenXR runtime that simulates a Quest 3, with Web XRSim and the XR Operator API layer'
arch=(x86_64)
url='https://developers.meta.com/horizon/documentation/unity/xrsim-intro/'
license=(LicenseRef-Meta-Platform-Technologies-SDK)
# From the ELF NEEDED lists and the libraries SIMULATOR.so dlopens.
depends=(gcc-libs glibc libglvnd libx11 libxau libxcb libxxf86vm python
         vulkan-driver vulkan-icd-loader)
# run_on_xrsim.sh starts Xvfb only when $DISPLAY is unusable; Debian makes these hard depends.
optdepends=('vulkan-swrast: software Vulkan (lavapipe), for a host without a usable GPU'
            'xorg-server-xvfb: run apps without a display'
            'xorg-xkbcomp: keymaps for Xvfb'
            'xkeyboard-config: keymaps for Xvfb'
            'godot: run the bundled Godot 4 templates and playtests'
            'ffmpeg: video stream from the Godot templates'
            'metavr-bin: the Meta VR CLI, whose `xrsim` commands control XR Simulator')
provides=("$_pkgname")
conflicts=("$_pkgname")
# MANIFEST.json records the sha256 of SIMULATOR.so and the layer: never strip.
options=(!strip !debug)
install=$pkgname.install
# Meta's catalogue lists this build at https://developers.meta.com/vr/downloads/unity/
# (show_in_dev_hub: false, and its package page is a 404).
_binid=28747213468274695
source=("${_pkgname}_${_debver}_amd64.zip::https://securecdn.oculus.com/binaries/download/?id=$_binid")
sha256sums=('f3e520ce3115c502aae359b93930daf21aa34306aefdcdd2f80ca3a450e55e54')

prepare() {
  bsdtar -xf "${_pkgname}_${_debver}_amd64.deb" data.tar.xz
}

package() {
  bsdtar -xf data.tar.xz -C "$pkgdir" ./opt ./usr
  local _dir=/opt/meta/xr-simulator

  # Register the runtime and the explicit API layer without making either active:
  # the .deb's postinst would claim /etc/xdg/openxr/1/active_runtime.json instead.
  # The loader reads library_path relative to the manifest, so make it absolute.
  install -d "$pkgdir/usr/share/openxr/1/api_layers/explicit.d"
  sed "s|\"\./SIMULATOR\.so\"|\"$_dir/xrsim/SIMULATOR.so\"|" \
    "$pkgdir$_dir/xrsim/meta_openxr_simulator.json" \
    > "$pkgdir/usr/share/openxr/1/openxr_meta_xrsim.json"
  sed "s|\"\./libXrApiLayer_METAX_operator\.so\"|\"$_dir/xr_operator/libXrApiLayer_METAX_operator.so\"|" \
    "$pkgdir$_dir/xr_operator/XrApiLayer_METAX_operator.json" \
    > "$pkgdir/usr/share/openxr/1/api_layers/explicit.d/XrApiLayer_METAX_operator.json"
  grep -q "\"$_dir/xrsim/SIMULATOR.so\"" "$pkgdir/usr/share/openxr/1/openxr_meta_xrsim.json"
  grep -q "\"$_dir/xr_operator/" "$pkgdir/usr/share/openxr/1/api_layers/explicit.d/XrApiLayer_METAX_operator.json"

  install -d "$pkgdir/usr/share/licenses/$pkgname"
  mv "$pkgdir/usr/share/doc/$_pkgname/copyright" "$pkgdir/usr/share/licenses/$pkgname/copyright"
  ln -s "$_dir/xrsim/openxr_simulator_notices.html" "$pkgdir/usr/share/licenses/$pkgname/notices.html"
  rmdir "$pkgdir/usr/share/doc/$_pkgname" "$pkgdir/usr/share/doc"
}
