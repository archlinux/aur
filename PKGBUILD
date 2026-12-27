# Maintainer: cantosun <dev at cantosun dot org>
pkgname=oneapi-toolkit
pkgver=2026.3.0
pkgrel=1
pkgdesc="Intel oneAPI Toolkit for Arch Linux."
arch=('x86_64')
url="https://www.intel.com/content/www/us/en/developer/tools/oneapi/toolkits.html"
license=('LicenseRef-Intel-EULA-Developer-Tools AND LicenseRef-Intel-Simplified')
install="${pkgname}.install"
depends=('level-zero-loader')
optdepends=('libnotify: VTune GUI'
            'glib2: VTune GUI'
            'gtk3: VTune GUI'
            'at-spi2-atk: VTune GUI'
            'libdrm: VTune GUI'
            'libxcb: VTune GUI'
            'libxcrypt-compat: VTune GUI'
            'xdg-utils: VTune GUI')
provides=('intel-oneapi-mkl' 'intel-oneapi-dnnl' 'intel-oneapi-tbb' 'intel-oneapi-dpl'
          'intel-oneapi-ccl' 'intel-oneapi-dpcpp-cpp-compiler' 'intel-oneapi-tcm'
          'intel-oneapi-compiler-shared-runtime-libs' 'intel-oneapi-compiler-shared-opencl-cpu'
          'intel-oneapi-compiler-shared-runtime' 'intel-oneapi-compiler-dpcpp-cpp-runtime-libs'
          'intel-oneapi-compiler-dpcpp-cpp-runtime' 'intel-oneapi-compiler-shared'
          'intel-oneapi-openmp' 'intel-oneapi-dpcpp-debugger' 'intel-oneapi-dpcpp-cpp'
          'intel-oneapi-ipp' 'intel-oneapi-ippcp' 'intel-oneapi-vtune'
          'intel-oneapi-mpi' 'intel-oneapi-libfabric' 'intel-oneapi-pti' 'intel-oneapi-umf'
          "intel-oneapi-basekit=${pkgver}"
          "intel-oneapi-base-toolkit=${pkgver}")
conflicts=('intel-oneapi-toolkit' 'intel-oneapi-basekit' 'intel-oneapi-base-toolkit'
           'intel-oneapi-basekit-2025' 'intel-oneapi-hpckit' 'intel-deep-learning-essentials'
           'intel-oneapi-common' 'intel-oneapi-dpcpp-cpp' 'intel-oneapi-dpcpp-cpp-compiler'
           'intel-oneapi-dpcpp-debugger' 'intel-oneapi-mkl' 'intel-oneapi-mkl-sycl'
           'intel-oneapi-dnnl' 'intel-oneapi-openmp' 'intel-oneapi-openmp-offload'
           'intel-oneapi-compiler-shared' 'intel-oneapi-compiler-shared-runtime'
           'intel-oneapi-compiler-shared-runtime-libs'
           'intel-oneapi-compiler-dpcpp-cpp-runtime'
           'intel-oneapi-compiler-dpcpp-cpp-runtime-libs'
           'intel-oneapi-tbb' 'intel-oneapi-tcm' 'intel-oneapi-umf')
options=('!strip' 'staticlibs')

# Intel registration center download URL for the 2026.3.0.488 offline installer.
source=("intel-oneapi-toolkit-2026.3.0.488_offline.sh::https://registrationcenter-download.intel.com/akdlm/IRC_NAS/55c47213-f11f-4715-83a6-51bc0416757c/intel-oneapi-toolkit-2026.3.0.488_offline.sh")
noextract=("intel-oneapi-toolkit-2026.3.0.488_offline.sh")
sha384sums=('03e27f26b2e358f70835a229e11c56ed850fb0c70d23ab4dc6c42d8fde7f94ede06d5a439be44bec57eb5e86fd3a49e8')

build() {
    sh "intel-oneapi-toolkit-2026.3.0.488_offline.sh" \
        --extract-folder "${srcdir}" --extract-only \
        --remove-extracted-files no --log "${srcdir}"/extract.log
}

package() {
    # The installer must not run as root and needs an isolated HOME so its
    # per-user install history cannot mark the product as already installed.
    # Strip fakeroot's environment so the installer does not mistake the
    # files it creates under ${srcdir} for root-owned files.
    rm -rf "${srcdir}/.intel-home" && install -d -o "$USER" "${pkgdir}"/opt/intel "${srcdir}"/.intel-home
    runuser -u "$USER" -- env \
        -u LD_PRELOAD \
        -u FAKEROOTKEY -u FAKEROOTFUID -u FAKEROOTFGID \
        -u FAKEROOTUID -u FAKEROOTGID -u FAKEROOTEUID -u FAKEROOTEGID \
        -u FAKEROOTSUID -u FAKEROOTSGID \
        HOME="${srcdir}/.intel-home" "intel-oneapi-toolkit-2026.3.0.488_offline"/install.sh \
        --silent --eula accept \
        --components all \
        --install-dir "${pkgdir}"/opt/intel/oneapi \
        --log-dir "${srcdir}"/ --ignore-errors

    # Remove install logs to make the package reproducible.
    rm -r "${pkgdir}/opt/intel/oneapi/logs" "${srcdir}/.intel-home"

    # Allow the low level compiler runtime libraries to be found.
    local _lib_path='/opt/intel/oneapi/compiler'
    local _ldso_conf="${pkgdir}"/etc/ld.so.conf.d
    install -d "${_ldso_conf}"
    echo "${_lib_path}/latest/lib" > "${_ldso_conf}/${pkgname}.conf"
    echo "${_lib_path}/latest/opt/compiler/lib" >> "${_ldso_conf}/${pkgname}.conf"

    # Collection of licenses used in oneAPI with pointers for all toolkits.
    local majmin
    majmin="$(echo "${pkgver}" | cut -d. -f1,2)"
    install -Dm644 "${pkgdir}/opt/intel/oneapi/licensing/latest/licensing/${majmin}/license.htm" \
                   "${pkgdir}/usr/share/licenses/${pkgname}/license.htm"

    # Fix an ldconfig warning by adjusting the symlink to a semver lib.
    local _lib="/opt/intel/oneapi/compiler/${majmin}/lib/libsycl-preview.so"
    local _ver=9.0.0
    ln -vsf "${_lib}.${_ver}" "${pkgdir}/${_lib}.${_ver%%.*}"

    # The Intel installer ships libur_loader and libur_sanitizer_layer as
    # identical regular files under their .so, .so.0, and .so.<version>
    # names. ldconfig requires the versioned names to be symlinks, so
    # recreate the chain and keep only the fully versioned file.
    local _libdir="${pkgdir}/opt/intel/oneapi/compiler/${majmin}/lib"
    local _soname _real
    for _soname in libur_loader libur_sanitizer_layer; do
        _real="$(find "${_libdir}" -maxdepth 1 -type f \
            -name "${_soname}.so.0.*" -printf '%f\n' | sort -V | tail -n 1)"
        [[ -n "${_real}" ]] || continue
        rm -f "${_libdir}/${_soname}.so" "${_libdir}/${_soname}.so.0"
        ln -vsf "${_real}" "${_libdir}/${_soname}.so.0"
        ln -vsf "${_soname}.so.0" "${_libdir}/${_soname}.so"
    done
}
