# Maintainer: AlphaJack <alphajack at tuta dot io>

pkgname="pengvin-git"
_pkgname="pengvin"
pkgver="0.3.0.r25.gbd66bed"
pkgrel="1"
pkgdesc="Native Linux runner for an Xbox Series X|S title dump (AMD RDNA GPUs, AVX2 CPUs)"
arch=("x86_64")
url="https://radicle.network/nodes/iris.radicle.network/rad:z2K8fticzSEZb5PF9YDFk2GHY3V3b"
license=("GPL-3.0-or-later")
depends=("gcc-libs" "glibc"
         # graphics
         "vulkan-icd-loader"
         # windowing
         "libxcb" "libx11" "libxshmfence" "libxrandr" "wayland" "libxcursor" "libxi" "libxss" "libxkbcommon-x11" "fontconfig"
         # audio
         "libpipewire" "alsa-lib" "libpulse"
         # run by the mod browser
         "git" "unzip")
makedepends=(# release signature check in prepare()
             "radicle"
             # rust or rustup, rustup follows the pin in rust-toolchain.toml
             "cargo"
             # shaders compiled at build time
             "glslang" "vulkan-headers"
             # listed by install.sh as build tools
             "python" "cmake" "ninja")
# tools of the optional `pengvin setup` steps, each step checks for its own
optdepends=("curl: setup downloads (fsr4, xess, ray-regeneration, dlss, dlssg)"
            "python: setup mesa, fsr-mfg, dlss, dlssg"
            "gcc: setup mesa, ray-regeneration, dlss, dlssg"
            "glslang: setup mesa, ray-regeneration, dlss, dlssg"
            "ninja: setup mesa, ray-regeneration"
            "make: setup mesa, dlssg"
            "patch: setup ray-regeneration, dlssg"
            "vulkan-headers: setup fsr-mfg, dlss, dlssg"
            "pkgconf: setup mesa"
            "flex: setup mesa"
            "bison: setup mesa"
            "cmake: setup ray-regeneration"
            "spirv-tools: setup fsr-mfg"
            "mingw-w64-gcc: setup fsr-mfg"
            "7zip: setup dlss"
            "rust: setup dlssg")
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=("!lto")
# radicle seeds serve the repository over plain git https
source=("${_pkgname}::git+https://iris.radicle.network/z2K8fticzSEZb5PF9YDFk2GHY3V3b.git#branch=main"
        "${_pkgname}.desktop"
        "${_pkgname}-title.desktop")
b2sums=("SKIP"
        "8e7c4b5240e35cbfc7c200ba082c0271ce07b78d40d50fbcf25690d2a3c897b0be1e82c8d535a7618efd702817a39f07d08039268628dbe7dc77db960288d55c"
        "2771f79d33de8ac065da679f666efa0bd76aada381966737e95cdeccffa831898fa81b6a2eeae10fefdfc02a9acb61bbc4acaece3bd97bf6d7d1cc2709566677")
# pinned like in install.sh: repository, release signer, first accepted main release
_rid="z2K8fticzSEZb5PF9YDFk2GHY3V3b"
_delegate="z6MkkqggdCL9gzKmDcrEYVjT4NW5TbB8E6jmkrnW34sj9oih"
_stable_base="bf8b867d61cf02a8379d2eae67941a0b53b10f5e"

pkgver() {
  cd "${_pkgname}"
  local _ver
  _ver=$(sed -n '/^\[workspace.package\]/,/^\[/s/^version = "\(.*\)"/\1/p' "Cargo.toml")
  printf "%s.r%s.g%s" "${_ver}" "$(git rev-list --count "HEAD")" "$(git rev-parse --short=7 "HEAD")"
}

prepare() {
  cd "${_pkgname}"
  # verify the delegate signature like install.sh, using a throwaway radicle profile
  # whose storage is the git mirror makepkg downloaded, no node needed
  export RAD_HOME="${srcdir}/radicle" RAD_PASSPHRASE=""
  rm -rf "${RAD_HOME}"
  rad auth --alias "makepkg" >"/dev/null"
  git clone -q --mirror "$(git remote get-url "origin")" "${RAD_HOME}/storage/${_rid}"
  local _signed _main
  _signed=$(rad inspect --sigrefs "rad:${_rid}" | awk -v key="${_delegate}" '$1 == key && $3 == "parent" { print $2 }')
  [[ "${_signed}" =~ ^[a-f0-9]{40}$ ]] || { error "Release signature not verified"; return 1; }
  _main=$(git -C "${RAD_HOME}/storage/${_rid}" cat-file "blob" "${_signed}:refs" | awk '$2 == "refs/heads/main" { print $1 }')
  [[ "${_main}" == "$(git rev-parse "HEAD")" ]] || { error "HEAD is not the signed main ${_main}"; return 1; }
  # downgrade guard: older signed refs still verify, so require the pinned release
  git merge-base --is-ancestor "${_stable_base}" "HEAD"
  # with rustup, rust-toolchain.toml selects the pinned toolchain
  cargo fetch --locked --target "${CARCH}-unknown-linux-gnu"
}

build() {
  cd "${_pkgname}"
  export CARGO_TARGET_DIR="target"
  # makepkg's RUSTFLAGS override .cargo/config.toml, which asks for target-cpu=native
  # so we add it back
  export RUSTFLAGS="-C target-cpu=native ${RUSTFLAGS}"
  cargo build --release --frozen -p "${_pkgname}"
}

package() {
  # binary
  install -D -m "755" "${srcdir}/${_pkgname}/target/release/${_pkgname}" "${pkgdir}/usr/bin/${_pkgname}"
  # desktop entries and icons
  install -D -m "644" "${srcdir}/${_pkgname}.desktop" "${pkgdir}/usr/share/applications/${_pkgname}.desktop"
  install -D -m "644" "${srcdir}/${_pkgname}-title.desktop" "${pkgdir}/usr/share/applications/${_pkgname}-title.desktop"
  local _size
  for _size in "256" "512"; do
    install -D -m "644" "${srcdir}/${_pkgname}/crates/pengvin-gui/assets/icon-${_size}.png" "${pkgdir}/usr/share/icons/hicolor/${_size}x${_size}/apps/${_pkgname}.png"
    install -D -m "644" "${srcdir}/${_pkgname}/crates/pengvin-gui/assets/title-${_size}.png" "${pkgdir}/usr/share/icons/hicolor/${_size}x${_size}/apps/${_pkgname}-title.png"
  done
  # controller rules
  install -D -m "644" -t "${pkgdir}/usr/lib/udev/rules.d" "${srcdir}/${_pkgname}"/udev/*.rules
  # example config
  install -D -m "644" "${srcdir}/${_pkgname}/config.example.toml" "${pkgdir}/usr/share/doc/${_pkgname}/config.example.toml"
}
