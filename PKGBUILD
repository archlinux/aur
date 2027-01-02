# Maintainer: txtsd <aur.archlinux@ihavea.quest>
# Maintainer: Patrik Plihal <patrik dot plihal at gmail dot com>

_pkgname=RadeonDeveloperToolSuite-2026-10-02-1872
pkgname=radeon-gpu-profiler
pkgver=2.7.1
pkgrel=2
pkgdesc='A suite of GUI applications that provide detailed low-level information on Radeon GPUs. (rgp, rga)'
arch=(x86_64)
url='https://gpuopen.com/rgp/'
license=('MIT')
depends=(
  sh
  brotli                  # libbrotlidec.so.1
  directx-shader-compiler # libdxcompiler.so
  fontconfig              # libfontconfig.so.1
  freetype2               # libfreetype.so.6
  glibc                   # ld-linux-x86-64.so.2, libc.so.6, libdl.so.2, libm.so.6, libpthread.so.0
  libdrm                  # libdrm.so.2, libdrm_amdgpu.so.1
  libgcc                  # libgcc_s.so.1
  libglvnd                # libEGL.so.1, libGLX.so.0, libOpenGL.so.0
  libice                  # libICE.so.6
  libpng                  # libpng16.so.16
  libsm                   # libSM.so.6
  libstdc++               # libstdc++.so.6
  libx11                  # libX11.so.6
  libxau                  # libXau.so.6
  libxdmcp                # libXdmcp.so.6
  libxkbcommon            # libxkbcommon.so.0
  libxkbcommon-x11        # libxkbcommon-x11.so.0
  libxml2-legacy          # libxml2.so.2
  wayland                 # libwayland-client.so.0, libwayland-cursor.so.0, libwayland-server.so.0, libwayland-egl.so.1
  xcb-util                # libxcb-util.so.1
  zlib                    # libz.so.1
)
options=(!debug !strip)
source=("https://gpuopen.com/download/${_pkgname}.tgz")
noextract=("${_pkgname}.tgz")
sha256sums=('SKIP')
install=radeon-gpu-profiler.install

prepare() {
  _fullpath=$(readlink -f "${_pkgname}.tgz" 2>&1)
  if (file "${_fullpath}" | grep gzip); then
    echo 'Source file is .tar.gz'
    bsdtar xzf "${_fullpath}"
  else
    echo 'Source file is .tar.gz.zip'
    gunzip --keep --force -c "${_fullpath}" > ./${_pkgname}.tar.gz
    bsdtar xzf "${_pkgname}.tar.gz"
  fi
}

package() {
  # copy to opt
  mkdir -p "${pkgdir}/opt/"
  cp -r "${_pkgname}/" "${pkgdir}/opt/${pkgname}/"

  mkdir -p "${pkgdir}/usr/bin/"

  # create launcher scripts
  # (prepended with QT_QPA_PLATFORM= for wayland compat)

  local binaries=(
    RadeonDeveloperPanel
    RadeonGPUAnalyzer
    RadeonGPUProfiler
    RadeonMemoryVisualizer
    RadeonRaytracingAnalyzer
  )

  for _binary in "${binaries[@]}"; do
    cat > "${pkgdir}/usr/bin/${_binary}" << EOF
#!/usr/bin/env sh
export LD_LIBRARY_PATH=/opt/${pkgname}/lib/
export QT_QPA_PLATFORM=
exec /opt/${pkgname}/${_binary}
EOF

    chmod 0755 "${pkgdir}/usr/bin/${_binary}"
  done

  install -dm755 "${pkgdir}/usr/share/licenses/${pkgname}"
  ln -s "/opt/${pkgname}/LICENSE.txt" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  ln -s "/opt/${pkgname}/EULA.txt" "${pkgdir}/usr/share/licenses/${pkgname}/EULA"
}
