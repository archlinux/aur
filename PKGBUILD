# Maintainer: llavon-ime contributors

_pkgname=llavon-ime-fcitx5
_srcname=ime-unix
_model_file=llavon-ime-v2-250m-Q4_K_M.gguf
pkgname=${_pkgname}-git
pkgver=0.13.2.r2.g7cf01c1
pkgrel=1
pkgdesc='Fcitx5 frontend and local inference service for Llavon IME'
arch=('x86_64' 'aarch64')
url='https://github.com/llavon-ime/ime-unix'
license=('BSD-2-Clause' 'MIT' 'Apache-2.0' 'BSL-1.0' 'CC-BY-NC-4.0')
# The bundled .NET trainer appends managed assemblies to its ELF executable.
# makepkg's strip pass removes that payload even though it is already stripped.
options=('!strip')
depends=('at-spi2-core' 'fcitx5' 'glibc' 'libgcc' 'libstdc++' 'sqlite' 'vulkan-icd-loader' 'xdg-utils' 'curl' 'tar' 'coreutils' 'qt6-base' 'qt6-wayland')
makedepends=('autoconf-archive' 'cmake' 'curl' 'dbus' 'git' 'ninja' 'python' 'tar' 'unzip' 'zip')
optdepends=(
    'fcitx5-configtool: graphical configuration for fcitx5'
    'vulkan-driver: Vulkan GPU acceleration'
)
provides=("${_pkgname}")
conflicts=("${_pkgname}" "${_pkgname}-preview-git" "${_pkgname}-preview-git-debug")
source=(
    "${_srcname}::git+https://github.com/llavon-ime/ime-unix.git#branch=main"
    "${_model_file}::https://huggingface.co/tony65535/llavon-ime-v2-250m-GGUF/resolve/main/${_model_file}"
)
sha256sums=('SKIP' 'SKIP')

pkgver() {
    cd "${_srcname}"

    local describe base_version
    describe="$(git describe --long --tags --abbrev=7 2>/dev/null || true)"
    if [[ -n "${describe}" ]]; then
        printf '%s\n' "${describe}" | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
        return
    fi

    base_version="$(sed -n 's/^project(llavon-ime VERSION \([^ ]*\).*/\1/p' fcitx5/CMakeLists.txt)"
    base_version="${base_version:-0.1.0}"
    printf '%s.r%s.g%s\n' "${base_version}" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

build() {
    git -C "${_srcname}" submodule update --init --recursive
    "${srcdir}/${_srcname}/vcpkg/bootstrap-vcpkg.sh" -disableMetrics

    cmake -S "${_srcname}/ime-unix-service" -B unix-service-build -G Ninja \
        -DCMAKE_BUILD_TYPE=None \
        -DCMAKE_INSTALL_PREFIX=/usr \
        -DCMAKE_TOOLCHAIN_FILE="${srcdir}/${_srcname}/vcpkg/scripts/buildsystems/vcpkg.cmake" \
        -DVCPKG_MANIFEST_FEATURES=llama-vulkan \
        -DLLAVON_IME_WARNINGS_AS_ERRORS=ON \
        -DLLAVON_IME_INSTALLED_MODEL_PATH="/usr/share/llavon-ime/models/${_model_file}" \
        -DIME_UNIX_SERVICE_BUILD_TESTS=ON
    cmake --build unix-service-build

    cmake -S "${_srcname}/fcitx5" -B build -G Ninja \
        -DCMAKE_BUILD_TYPE=None \
        -DCMAKE_INSTALL_PREFIX=/usr \
        -DCMAKE_TOOLCHAIN_FILE="${srcdir}/${_srcname}/vcpkg/scripts/buildsystems/vcpkg.cmake" \
        -DLLAVON_IME_INSTALLED_MODEL_PATH="/usr/share/llavon-ime/models/${_model_file}" \
        -DLLAVON_IME_DISPLAY_VERSION="${pkgver}" \
        -DLLAVON_IME_WARNINGS_AS_ERRORS=ON \
        -DLLAVON_IME_BUILD_TESTS=OFF
    cmake --build build

    cmake -S "${_srcname}/engine" -B engine-tests -G Ninja \
        -DCMAKE_BUILD_TYPE=None \
        -DCMAKE_TOOLCHAIN_FILE="${srcdir}/${_srcname}/vcpkg/scripts/buildsystems/vcpkg.cmake" \
        -DLLAVON_IME_WARNINGS_AS_ERRORS=ON \
        -DLLAVON_IME_ENGINE_BUILD_TESTS=ON
    cmake --build engine-tests --target llavon_ime_tests llavon_ime_rawkey_tests
}

check() {
    ctest --test-dir unix-service-build --output-on-failure
    ctest --test-dir engine-tests --output-on-failure -R '^llavon_ime_(tests|rawkey_tests)$'
}

package() {
    DESTDIR="${pkgdir}" cmake --install unix-service-build
    DESTDIR="${pkgdir}" cmake --install build
    install -Dm644 "${srcdir}/${_model_file}" \
        "${pkgdir}/usr/share/llavon-ime/models/${_model_file}"
    if [[ "${CARCH}" == "x86_64" ]]; then
        local trainer_staging
        trainer_staging="$(mktemp -d)"
        "${srcdir}/unix-service-build/llavon-ime-lora" install-trainer --output-dir "${trainer_staging}"
        mkdir -p "${pkgdir}/usr/lib/llavon-ime/tools/lora"
        cp -a "${trainer_staging}/." "${pkgdir}/usr/lib/llavon-ime/tools/lora/"
        chmod -R a+rX "${pkgdir}/usr/lib/llavon-ime/tools/lora"
        chmod 0644 "${pkgdir}/usr/lib/llavon-ime/tools/lora/trainer-release.json"
        rm -rf "${trainer_staging}"
    else
        echo "No pinned LoRA Trainer release exists for ${CARCH}; install it from the input method settings instead." >&2
    fi
    cmake \
        -DVCPKG_INSTALLED_DIR="${srcdir}/unix-service-build/vcpkg_installed" \
        -DDESTINATION="${pkgdir}/usr/share/licenses/${pkgname}" \
        -DPROJECT_ROOT="${srcdir}/${_srcname}" \
        -P "${srcdir}/${_srcname}/scripts/install-licenses.cmake"
}
