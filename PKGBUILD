# Maintainer: AlphaJack <alphajack at tuta dot io>

pkgname="pengvin-git"
_pkgname="pengvin"
pkgver="0.3.2.r28.gd3d6687"
pkgrel="1"
pkgdesc="Run an Xbox Series title natively on Linux"
arch=("x86_64")
url="https://radicle.network/nodes/iris.radicle.network/rad:z2K8fticzSEZb5PF9YDFk2GHY3V3b"
license=("GPL-3.0-or-later")
depends=("gcc-libs" "glibc"
         # graphics
         "vulkan-icd-loader" "vulkan-driver" "libglvnd"
         # windowing
         "libxcb" "libx11" "libxrender" "wayland" "libxcursor" "libxi" "libxss" "libxkbcommon-x11" "fontconfig" "dbus"
         # audio
         "alsa-lib" "libpulse"
         # mod browser
         "git" "unzip"
         # `pengvin setup mesa` builds the patched RADV the title runs on
         "python" "gcc" "pkgconf" "ninja" "glslang" "make" "flex" "bison" "libxshmfence" "libxrandr")
makedepends=("radicle" "cargo")
# each optional `pengvin setup` step and mod build checks for its own tools
optdepends=(# setup and mod builds
            "curl: build mods, setup fsr4, xess, ray-regeneration, dlss, dlssg, dlssnr"
            "rust: build mods, setup dlssg"
            # setup
            "patch: setup ray-regeneration, dlssg"
            "vulkan-headers: setup fsr-mfg, dlss, dlssg, dlssnr"
            "cmake: setup ray-regeneration"
            "spirv-tools: setup fsr-mfg"
            "mingw-w64-gcc: setup fsr-mfg"
            "7zip: setup dlss"
            "python-numpy: setup dlss"
            # mod builds
            "libpipewire: build mods"
            "openssl: build mods"
            # mods
            "libsndfile: audio files in mods"
            # cpu priority
            "polkit: CPU priority scheduler")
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
_stable_base="789ee140fe5e85ee299466309e2036eb356c01b4"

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
  # like install.sh, skip the slint interpreter
  cargo build --release --frozen -p "${_pkgname}" --no-default-features --features "launcher"
  # root helper, upstream builds it without target-cpu=native
  RUSTFLAGS="${RUSTFLAGS#-C target-cpu=native }" cargo build --release --frozen -p "${_pkgname}-priority" --target "${CARCH}-unknown-linux-gnu"
}

package() {
  # binary
  install -D -m "755" "${srcdir}/${_pkgname}/target/release/${_pkgname}" "${pkgdir}/usr/bin/${_pkgname}"
  # pengvin looks for it next to its own binary and installs it via pkexec
  install -D -m "755" "${srcdir}/${_pkgname}/target/${CARCH}-unknown-linux-gnu/release/${_pkgname}-priority" "${pkgdir}/usr/bin/${_pkgname}-priority"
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
