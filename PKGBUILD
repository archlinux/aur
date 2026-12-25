# Maintainer: Yakov Till <yakov.till@gmail.com>

pkgbase=poulsback
pkgname=(
    linux-poulsback
    linux-poulsback-headers
    poulsback-mesa
    poulsback-vaapi
    xf86-video-poulsback
    poulsback
)
pkgver=0.1.0beta
pkgrel=1
_gh_tag=v0.1.0+beta
pkgdesc='Open driver stack for Intel GMA 500 (Poulsbo) and GMA 600 (Oak Trail)'
arch=('i686')
url='https://poulsback.in/'
license=('MIT')

# On a version bump, take _kernel and _mesa from the new tag's
# kernel/linux/6.1.*/sources.lock.json and src/gallium/graphics.lock.json; prepare()
# refuses a tree whose locks disagree with these pins.
_kernel=6.1.193
_kernelver="${_kernel}-poulsback"
_mesa=26.3.1
_wayland_protocols=1.49
_meson=1.12.1
_pbsrc="poulsback-0.1.0-beta"

makedepends=(
    'bc' 'bison' 'cpio' 'flex' 'gnupg' 'kmod' 'libelf' 'openssl' 'patch'
    'perl' 'python' 'python-mako' 'ninja' 'pkgconf'
    'expat' 'libdrm' 'libglvnd' 'libunwind' 'libva' 'lm_sensors' 'lua54' 'mesa'
    'libx11' 'libxcb' 'libxext' 'libxrandr' 'libxshmfence' 'libxxf86vm'
    'libxfixes' 'libxdamage' 'libxrender' 'libpciaccess'
    'xorgproto' 'xorg-server-devel' 'pixman' 'systemd' 'wayland' 'zlib' 'zstd'
)

source=(
    "poulsback-${pkgver}.tar.gz::https://github.com/ishad0w/poulsback/archive/refs/tags/${_gh_tag}.tar.gz"
    "linux-${_kernel}.tar.xz::https://cdn.kernel.org/pub/linux/kernel/v6.x/linux-${_kernel}.tar.xz"
    "linux-${_kernel}.tar.signature::https://cdn.kernel.org/pub/linux/kernel/v6.x/linux-${_kernel}.tar.sign"
    "mesa-${_mesa}.tar.xz::https://archive.mesa3d.org/mesa-${_mesa}.tar.xz"
    "wayland-protocols-${_wayland_protocols}.tar.xz::https://gitlab.freedesktop.org/wayland/wayland-protocols/-/releases/${_wayland_protocols}/downloads/wayland-protocols-${_wayland_protocols}.tar.xz"
    "meson-${_meson}-py3-none-any.whl::https://files.pythonhosted.org/packages/57/99/36cd25f9598eef70db97577440a70a360af505f6f01c2338a18d1556079c/meson-${_meson}-py3-none-any.whl"
)
noextract=(
    "linux-${_kernel}.tar.xz"
    "mesa-${_mesa}.tar.xz"
    "wayland-protocols-${_wayland_protocols}.tar.xz"
    "meson-${_meson}-py3-none-any.whl"
)
sha256sums=(
    '16cf053b12b15ebab2893439bac49645cb5e09643c1e0f353ba019cd54aa39ba'
    'e47276bbbc8aa191c5421ff2f6e0da87e25073042bc242e4afb1e53ab4ddcd80'
    '29df9518219a03ffd47799688c70ff5f8dceb7b410ecb7cbc4edbb34750134af'
    '4e4e438eac7b840a9383988cbb7c08dad8041da544b9319fc26d319fa7348961'
    'ec4c8f74942d6dff7ace8b4ce4764f0ef9ff618a935d974ea77edee2ad240b14'
    '930bc7542cbd9f57009e182fd014eba48cf1a0180a7b9006d2d32d8f168d8b02'
)

prepare() {
    cd "${srcdir}"
    local pbsrc="${_pbsrc}"
    local stamp="${srcdir}/mesa-work/.prepared"
    local wanted="${_mesa} ${_pbsrc} $(cd "${pbsrc}/src/gallium/mesa/patches" && cat series | tr '\n' ' ')$(ls "${pbsrc}"/src/gallium/mesa/patches/*.patch >/dev/null 2>&1 && cat "${pbsrc}"/src/gallium/mesa/patches/*.patch | sha256sum | cut -d' ' -f1)"
    if [ ! -d "${srcdir}/mesa-work/mesa-source" ] || [ "$(cat "${stamp}" 2>/dev/null)" != "${wanted}" ]; then
        # A rebuild would re-apply the Mesa patch series and overlay onto an already prepared tree.
        rm -rf "${srcdir}/mesa-work"
        mkdir -p "${srcdir}/mesa-work/mesa-source" "${srcdir}/mesa-work/wayland-protocols"
        tar -xf "${srcdir}/mesa-${_mesa}.tar.xz" --strip-components=1 -C "${srcdir}/mesa-work/mesa-source"
        tar -xf "${srcdir}/wayland-protocols-${_wayland_protocols}.tar.xz" --strip-components=1 -C "${srcdir}/mesa-work/wayland-protocols"

        local patches="${pbsrc}/src/gallium/mesa/patches"
        local patchfile
        for patchfile in $(cd "${patches}" && cat series); do
            patch --batch --forward --fuzz=0 -d "${srcdir}/mesa-work/mesa-source" -p1 \
                -i "${srcdir}/${patches}/${patchfile}"
        done

        local overlay="${srcdir}/mesa-work/mesa-source/src/gallium/drivers/poulsback"
        mkdir -p "${overlay}"
        cp -a "${pbsrc}/src/gallium/mesa/poulsback/." "${overlay}/"
        cp -a "${pbsrc}/src/compiler" "${overlay}/compiler"
        cp -a "${pbsrc}/src/raster" "${overlay}/raster"
        cp -a "${pbsrc}/include/uapi/poulsback" "${overlay}/uapi"
        cp "${pbsrc}/tests/unit/test_fs_nir.cpp" "${pbsrc}/tests/unit/sgx535_use_sim.c" \
            "${pbsrc}/tests/unit/sgx535_use_sim.h" "${overlay}/tests/"
        printf '%s' "${wanted}" > "${stamp}"
    fi
    # The kernel compile dominates the build; keep it across a rebuild unless the pinned
    # kernel or tag changed.
    local kstamp="${srcdir}/kernel-build/.stamp"
    local kwant="${_kernel} ${_pbsrc}"
    if [ "$(cat "${kstamp}" 2>/dev/null)" != "${kwant}" ]; then
        rm -rf "${srcdir}/kernel-build"
    fi
    if [ ! -d "${srcdir}/meson-py/mesonbuild" ]; then
        python3 -m zipfile -e "${srcdir}/meson-${_meson}-py3-none-any.whl" "${srcdir}/meson-py"
    fi
    # The poulsback tag's own locks must name the kernel and Mesa this PKGBUILD pins.
    local lockver
    lockver=$(sed -n 's/^[[:space:]]*"version": "\([^"]*\)",/\1/p' "${pbsrc}"/kernel/linux/6.1.*/sources.lock.json | head -n 1)
    if [ "${lockver}" != "${_kernel}" ]; then
        echo "poulsback: kernel lock is ${lockver}, PKGBUILD pins ${_kernel}" >&2
        return 1
    fi
    local mesaver
    mesaver=$(sed -n 's/.*"filename": "mesa-\([^"]*\)\.tar\.xz",/\1/p' "${pbsrc}/src/gallium/graphics.lock.json" | head -n 1)
    if [ "${mesaver}" != "${_mesa}" ]; then
        echo "poulsback: Mesa lock is ${mesaver}, PKGBUILD pins ${_mesa}" >&2
        return 1
    fi

    # The checked-in resolved kernel config carries the symbols Kconfig derives from Debian's
    # GCC 12 toolchain (CC/GCC/AS/LD/PAHOLE versions, GCC_PLUGINS). Olddefconfig with Arch's
    # GCC 15 differs on exactly those; ignore them in the compare so every other change in
    # the resolved configuration still fails the build.
    python3 - "${pbsrc}/tools/kernel_config.py" <<'PYEOF'
import pathlib
import sys

path = pathlib.Path(sys.argv[1])
text = path.read_text()
old = "    if compare and resolved != expected.read_text():"
new = """    def _strip_toolchain(text):
        import re
        skip = re.compile(
            r"^(?:CONFIG_|# CONFIG_)(?:CC_|GCC_|AS_|LD_|PAHOLE_|CLANG_|LLD_|RANDSTRUCT_(?:FULL|PERFORMANCE))"
        )
        return [line for line in text.splitlines() if not skip.match(line)]
    if compare and _strip_toolchain(resolved) != _strip_toolchain(expected.read_text()):"""
if "_strip_toolchain" not in text:
    if text.count(old) != 1:
        raise SystemExit("kernel_config.py: expected comparison line not found")
    path.write_text(text.replace(old, new, 1))
PYEOF

}

build() {
    cd "${srcdir}/mesa-work"
    local pbsrc="${srcdir}/${_pbsrc}"
    local raster="${srcdir}/mesa-work/mesa-build/src/gallium/drivers/poulsback/libpoulsback.a"

    export PYTHONPATH="${srcdir}/meson-py"
    PKG_CONFIG_LIBDIR=/nonexistent PKG_CONFIG_PATH='' \
        python3 -m mesonbuild.mesonmain setup wl-build wayland-protocols \
            --prefix="${srcdir}/mesa-work/mesa-deps" --libdir=lib -Dtests=false --wrap-mode=nofallback
    ninja -C wl-build install

    export PKG_CONFIG_PATH="${srcdir}/mesa-work/mesa-deps/lib/pkgconfig:${srcdir}/mesa-work/mesa-deps/share/pkgconfig"
    local cpu_flags
    cpu_flags="$(python3 -I -B "${pbsrc}/tools/build_targets.py" cpu-flags)"
    export CFLAGS="${cpu_flags} -D_FILE_OFFSET_BITS=64"
    export CXXFLAGS="${CFLAGS}"
    python3 -I -B "${pbsrc}/tools/build_targets.py" check-c gcc ${CFLAGS}
    python3 -I -B "${pbsrc}/tools/build_targets.py" check-c++ g++ ${CXXFLAGS}
    export LDFLAGS='-Wl,-Bsymbolic-functions'
    python3 -m mesonbuild.mesonmain setup mesa-build mesa-source \
        --prefix=/usr --libdir=lib --buildtype=release \
        -Db_ndebug=true -Dpoulsback-selfcheck=false \
        -Dgallium-drivers=poulsback '-Dvulkan-drivers=[]' \
        -Dplatforms=x11,wayland -Dlegacy-wayland=bind-wayland-display \
        -Dglx=dri -Degl=enabled -Dgbm=enabled \
        -Dopengl=true -Dgles1=enabled -Dgles2=enabled \
        -Dglvnd=enabled -Dglvnd-vendor-name=poulsback \
        -Dllvm=disabled -Dgallium-va=disabled -Dbuild-tests=false -Dwrap_mode=nofallback
    ninja -j"$(nproc)" -C mesa-build
    python3 -m mesonbuild.mesonmain test -C mesa-build --no-rebuild --print-errorlogs \
        poulsback-glvnd-patch poulsback-loader-refusal
    DESTDIR="${srcdir}/mesa-work/mesa-install" \
        python3 -m mesonbuild.mesonmain install -C mesa-build --no-rebuild --quiet

    unset CFLAGS CXXFLAGS LDFLAGS
    mkdir -p "${srcdir}/mesa-work/ddx" "${srcdir}/mesa-work/va"
    python3 -I -B "${pbsrc}/packaging/tools/build-ddx.py" \
        --driver "${pbsrc}" --raster "${raster}" \
        --output "${srcdir}/mesa-work/ddx/poulsback_drv.so" --server xorg
    python3 -I -B "${pbsrc}/packaging/tools/check-ddx-module.py" \
        "${srcdir}/mesa-work/ddx/poulsback_drv.so" --server xorg \
        --sdk-dir "$(pkg-config --variable=sdkdir xorg-server)"
    python3 -I -B "${pbsrc}/tools/build-va.py" \
        --output "${srcdir}/mesa-work/va" --raster-lib "${raster}"

    unset PYTHONPATH PKG_CONFIG_PATH
    mkdir -p "${srcdir}/kernel-inputs"
    ln -sf "${srcdir}/linux-${_kernel}.tar.xz" "${srcdir}/kernel-inputs/linux-${_kernel}.tar.xz"
    ln -sf "${srcdir}/linux-${_kernel}.tar.signature" "${srcdir}/kernel-inputs/linux-${_kernel}.tar.sign"
    if [ "$(cat "${srcdir}/kernel-build/.stamp" 2>/dev/null)" != "${_kernel} ${_pbsrc}" ]; then
        python3 -I -B "${pbsrc}/tools/build-kernel.py" \
            --inputs "${srcdir}/kernel-inputs" \
            --output "${srcdir}/kernel-build" \
            --jobs "$(nproc)"
        printf '%s' "${_kernel} ${_pbsrc}" > "${srcdir}/kernel-build/.stamp"
    fi
}

latestver() {
    curl -fsSL https://api.github.com/repos/ishad0w/poulsback/releases/latest |
        sed -n 's/.*"tag_name": "v\([^"]*\)".*/\1/p' |
        sed 's/+//'
}

package_linux-poulsback() {
    pkgdesc="Linux ${_kernel} with the Poulsback GMA500/600 driver"
    install='linux-poulsback.install'
    # The kernel signs every module (CONFIG_MODULE_SIG_ALL); strip discards the appended
    # PKCS#7 signature, so the modules ship as built.
    options=('!strip' '!debug')
    depends=('coreutils' 'initramfs' 'kmod')
    optdepends=(
        'linux-poulsback-headers: headers and scripts for building modules'
        'linux-firmware: firmware images needed for some devices'
        'wireless-regdb: to set the correct wireless channels of your country'
    )
    license=('GPL-2.0-only' 'MIT')
    backup=('etc/xdg/autostart/poulsback-notice.desktop')

    local pbsrc="${srcdir}/${_pbsrc}"
    local payload="${srcdir}/kernel-build/payload"
    local moddir="${pkgdir}/usr/lib/modules/${_kernelver}"
    install -Dm644 "${payload}/boot/vmlinuz" "${moddir}/vmlinuz"
    cp -a "${payload}/modules/${_kernelver}/." "${moddir}/"
    # mkinitcpio's 90-mkinitcpio-install hook generates /etc/mkinitcpio.d/linux-poulsback.preset
    # from this file and keeps /boot/vmlinuz-linux-poulsback and its initramfs in step with
    # the module tree; the kms hook picks poulsback.ko from drivers/gpu/drm/.
    printf '%s\n' 'linux-poulsback' > "${moddir}/pkgbase"

    install -Dm755 "${pbsrc}/packaging/files/notice/notice" "${pkgdir}/usr/libexec/poulsback/notice"
    install -Dm644 "${pbsrc}/packaging/files/notice/poulsback-notice.desktop" "${pkgdir}/etc/xdg/autostart/poulsback-notice.desktop"
    install -Dm644 "${pbsrc}/packaging/files/notice/70-poulsback-sleep.rules" "${pkgdir}/usr/lib/udev/rules.d/70-poulsback-sleep.rules"
    install -Dm755 "${pbsrc}/packaging/files/cpu-power-control/cpu-power-control" "${pkgdir}/usr/libexec/poulsback/cpu-power-control"
    install -Dm644 "${pbsrc}/packaging/files/cpu-power-control/poulsback-cpu-power-control.service" "${pkgdir}/usr/lib/systemd/system/poulsback-cpu-power-control.service"

    install -Dm644 "${pbsrc}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644 "${pbsrc}/NOTICES.md" "${pkgdir}/usr/share/licenses/${pkgname}/NOTICES.md"
    install -Dm644 "${pbsrc}/LICENSES/GPL-2.0-only.txt" "${pkgdir}/usr/share/licenses/${pkgname}/GPL-2.0-only.txt"
    install -Dm644 "${pbsrc}/LICENSES/Linux-syscall-note.txt" "${pkgdir}/usr/share/licenses/${pkgname}/Linux-syscall-note.txt"
}

package_linux-poulsback-headers() {
    pkgdesc="Headers and module build files for Linux ${_kernel}-poulsback"
    depends=('binutils' 'glibc' 'libelf' 'libgcc' 'openssl' 'pahole' 'xxhash' 'zlib' 'zstd')
    provides=('LINUX-HEADERS')
    license=('GPL-2.0-only' 'MIT')

    local pbsrc="${srcdir}/${_pbsrc}"
    local payload="${srcdir}/kernel-build/payload"
    local builddir="${pkgdir}/usr/lib/modules/${_kernelver}/build"
    install -dm755 "${builddir}"
    cp -a "${payload}/headers/." "${builddir}/"
    install -Dm644 "${payload}/boot/config" "${builddir}/.config"
    install -Dm644 "${payload}/boot/System.map" "${builddir}/System.map"
    # The dtc include-prefix links of other architectures point outside the header tree.
    find "${builddir}" -xtype l -delete
    mkdir -p "${pkgdir}/usr/src"
    ln -sr "${builddir}" "${pkgdir}/usr/src/linux-poulsback"

    install -Dm644 "${pbsrc}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644 "${pbsrc}/NOTICES.md" "${pkgdir}/usr/share/licenses/${pkgname}/NOTICES.md"
    install -Dm644 "${pbsrc}/LICENSES/GPL-2.0-only.txt" "${pkgdir}/usr/share/licenses/${pkgname}/GPL-2.0-only.txt"
    install -Dm644 "${pbsrc}/LICENSES/Linux-syscall-note.txt" "${pkgdir}/usr/share/licenses/${pkgname}/Linux-syscall-note.txt"
}

package_poulsback-mesa() {
    pkgdesc='Poulsback OpenGL/EGL vendor for libglvnd (SGX535 Gallium driver)'
    install='poulsback-mesa.install'
    depends=('glibc' 'libdrm' 'expat' 'libgcc' 'libstdc++' 'libx11' 'libxcb'
        'libxext' 'libxshmfence' 'libxxf86vm' 'lm_sensors' 'wayland' 'zlib' 'zstd'
        'libglvnd' 'mesa')
    license=('MIT')

    local pbsrc="${srcdir}/${_pbsrc}"
    local mi="${srcdir}/mesa-work/mesa-install"
    install -Dm755 "${mi}/usr/lib/libEGL_poulsback.so.0" "${pkgdir}/usr/lib/libEGL_poulsback.so.0"
    install -Dm755 "${mi}/usr/lib/libGLX_poulsback.so.0" "${pkgdir}/usr/lib/libGLX_poulsback.so.0"
    install -Dm755 "${mi}/usr/lib/poulsback/libgallium-poulsback-${_mesa}.so" \
        "${pkgdir}/usr/lib/poulsback/libgallium-poulsback-${_mesa}.so"
    install -Dm755 "${mi}/usr/lib/gbm/poulsback_gbm.so" "${pkgdir}/usr/lib/gbm/poulsback_gbm.so"
    install -Dm755 "${mi}/usr/lib/dri/poulsback_glx_dri.so" "${pkgdir}/usr/lib/dri/poulsback_glx_dri.so"
    install -Dm644 "${mi}/usr/share/glvnd/egl_vendor.d/10_poulsback.json" \
        "${pkgdir}/usr/share/glvnd/egl_vendor.d/10_poulsback.json"

    install -Dm644 "${pbsrc}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644 "${pbsrc}/NOTICES.md" "${pkgdir}/usr/share/licenses/${pkgname}/NOTICES.md"
}

package_poulsback-vaapi() {
    pkgdesc='Poulsback VA-API video driver (hardware decode on MSVDX)'
    install='poulsback-vaapi.install'
    depends=('glibc' 'libgcc' 'libdrm' 'libva' 'libx11' 'libxcb')
    license=('MIT')
    backup=('etc/profile.d/poulsback-env.sh' 'etc/X11/xinit/xinitrc.d/60-poulsback-env.sh')

    local pbsrc="${srcdir}/${_pbsrc}"
    install -Dm755 "${srcdir}/mesa-work/va/poulsback_drv_video.so" \
        "${pkgdir}/usr/lib/dri/poulsback_drv_video.so"
    ln -s poulsback_drv_video.so "${pkgdir}/usr/lib/dri/poulsback_glx_drv_video.so"

    sh "${pbsrc}/packaging/files/env/install.sh" "${pkgdir}" gentoo

    install -Dm644 "${pbsrc}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644 "${pbsrc}/NOTICES.md" "${pkgdir}/usr/share/licenses/${pkgname}/NOTICES.md"
}

package_xf86-video-poulsback() {
    pkgdesc='Poulsback Xorg video driver for Intel GMA 500/600'
    install='xf86-video-poulsback.install'
    depends=('glibc' 'libgcc' 'libdrm' 'xorg-server')
    license=('MIT')

    local pbsrc="${srcdir}/${_pbsrc}"
    install -Dm755 "${srcdir}/mesa-work/ddx/poulsback_drv.so" \
        "${pkgdir}/usr/lib/xorg/modules/drivers/poulsback_drv.so"
    install -Dm644 "${pbsrc}/src/xorg/10-poulsback.conf" \
        "${pkgdir}/usr/share/X11/xorg.conf.d/10-poulsback.conf"

    install -Dm644 "${pbsrc}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644 "${pbsrc}/NOTICES.md" "${pkgdir}/usr/share/licenses/${pkgname}/NOTICES.md"
}

package_poulsback() {
    pkgdesc='Open driver stack for Intel GMA 500/600 (kernel, Mesa, VA-API, Xorg driver)'
    depends=(
        "linux-poulsback=${pkgver}"
        "linux-poulsback-headers=${pkgver}"
        "poulsback-mesa=${pkgver}"
        "poulsback-vaapi=${pkgver}"
        "xf86-video-poulsback=${pkgver}"
    )
    optdepends=('xf86-video-vesa: fallback Xorg driver when Poulsback does not bind')
    license=('MIT')

    local pbsrc="${srcdir}/${_pbsrc}"
    install -Dm644 "${pbsrc}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644 "${pbsrc}/NOTICES.md" "${pkgdir}/usr/share/licenses/${pkgname}/NOTICES.md"
}
