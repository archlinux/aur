pkgname=patchy-image-editor-bin
pkgver=1.61
pkgrel=2
pkgdesc="Open-source image editor focused on PSD compatibility (binary release)"
arch=('x86_64')
url="https://github.com/SethRobinson/Patchy"
license=('MIT')
depends=(
  'libgcc'
  'libgomp'
  'libstdc++'
  'qt6-base'
  'qt6-declarative'
  'qt6-imageformats'
  'qt6-svg'
  'qt6-webengine'
)
makedepends=('ostree' 'patchelf')
optdepends=(
  'alsa-utils: sound effects through ALSA'
  'gegl: GEGL filters'
  'kimageformats: additional image formats, including HEIC/HEIF'
  'libgphoto2: import from cameras'
  'libheif: HEIC/HEIF codec support'
  'libpulse: sound effects through PulseAudio or PipeWire'
  'onnxruntime-cpu: Object Selection'
  'pipewire: sound effects through PipeWire'
  'sane: import from scanners'
)
provides=("patchy-image-editor=${pkgver}")
conflicts=('patchy-image-editor' 'patchy-image-editor-git')
options=('!debug' '!strip')
source=(
  "https://github.com/SethRobinson/Patchy/releases/download/v${pkgver}/PatchyLinux.flatpak"
  'LICENSE'
)
sha256sums=('bcda692df18cfcbd45adbfe37eb7db97591d594a8b32bff5e6cd3f2d5d8cc5a1'
            'bbc50c8c376e0e5980939be7df6769feed1a30289c7efc6391b204dfb15de88d')

prepare() {
  local bundle="${srcdir}/PatchyLinux.flatpak"
  local commit
  local repo="${srcdir}/ostree-repo"

  ostree --repo="${repo}" init --mode=bare-user-only
  ostree --repo="${repo}" static-delta apply-offline "${bundle}"
  commit="$(ostree --repo="${repo}" static-delta show "${bundle}" | sed -n 's/^To: //p')"
  [[ -n "${commit}" ]] || {
    error 'Unable to determine the Flatpak OSTree commit'
    return 1
  }
  ostree --repo="${repo}" checkout --user-mode --union "${commit}" patchy-flatpak
  patchelf --remove-rpath patchy-flatpak/files/bin/patchy
}

check() {
  local appdir="${srcdir}/patchy-flatpak/files"
  local binary

  for binary in patchy patchy-gegl-host; do
    ldd -r "${appdir}/bin/${binary}" > "${binary}-ldd.log"
    if grep -Eq 'not found|undefined symbol' "${binary}-ldd.log"; then
      cat "${binary}-ldd.log"
      return 1
    fi
  done
  PATCHY_NO_UPDATE_CHECK=1 QT_QPA_PLATFORM=offscreen \
    "${appdir}/bin/patchy" --version | grep -Fx "Patchy ${pkgver}"
}

package() {
  local appdir="${srcdir}/patchy-flatpak/files"
  local libdir="${pkgdir}/usr/lib/patchy"

  # Patchy finds its helpers beside its binary and its data at
  # <binary folder>/../share/patchy, so the binary stays in its own prefix.
  install -Dm755 -t "${libdir}/bin" "${appdir}/bin/patchy" "${appdir}/bin/patchy-gegl-host"
  ln -s /usr/share "${libdir}/share"
  ln -s /usr/bin/patchy-mcp "${libdir}/bin/patchy-mcp"

  # The GEGL filters load libgegl from <binary folder>/gegl/lib and take the
  # module, extension and catalog folders beside it. Use the Arch packages.
  install -d "${libdir}/bin/gegl/lib" "${libdir}/bin/gegl/share"
  ln -s /usr/lib/libgegl-0.4.so.0 /usr/lib/gegl-0.4 /usr/lib/babl-0.1 "${libdir}/bin/gegl/lib/"
  ln -s /usr/share/locale "${libdir}/bin/gegl/share/locale"

  # pacman updates Patchy, so turn off its own update check.
  install -d "${pkgdir}/usr/bin"
  printf '%s\n' '#!/bin/sh' 'PATCHY_NO_UPDATE_CHECK=1 exec /usr/lib/patchy/bin/patchy "$@"' \
    > "${pkgdir}/usr/bin/patchy"
  printf '%s\n' '#!/bin/sh' 'exec /usr/bin/patchy --mcp-connector "$@"' \
    > "${pkgdir}/usr/bin/patchy-mcp"
  chmod 755 "${pkgdir}/usr/bin/patchy" "${pkgdir}/usr/bin/patchy-mcp"

  install -d "${pkgdir}/usr/share"
  cp -a "${appdir}/share/applications" "${pkgdir}/usr/share/"
  cp -a "${appdir}/share/icons" "${pkgdir}/usr/share/"
  cp -a "${appdir}/share/metainfo" "${pkgdir}/usr/share/"
  cp -a "${appdir}/share/patchy" "${pkgdir}/usr/share/"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
