# Maintainer: AlphaJack <alphajack at tuta dot io>

pkgname="pengvin-git"
_pkgname="pengvin"
pkgver=0.3.4.r41.g149cd17
pkgrel=1
pkgdesc="Run Grand Theft Auto VI natively on Linux"
arch=("x86_64")
url="https://pengvin.dev"
license=("GPL-3.0-or-later")
depends=("libgcc" "glibc>=2.39"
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
makedepends=("cargo")
# each optional `pengvin setup` step and mod build checks for its own tools
optdepends=(# setup and mod builds
            "curl: build mods, setup fsr4, xess, xmx, xefg, ray-regeneration, dlss, dlssg, dlssnr, nouveau"
            "rust: build mods, setup dlssg, mesa for nvidia (NVK)"
            # setup
            "patch: setup ray-regeneration, dlss, dlssg, dlssnr"
            "vulkan-headers: setup fsr-mfg, dlss, dlssg, dlssnr"
            "cmake: setup ray-regeneration, xefg"
            "spirv-tools: setup fsr-mfg, dlss, mesa for nvidia (NVK) and intel (ANV)"
            "mingw-w64-gcc: setup fsr-mfg"
            "7zip: setup dlss"
            "python-numpy: setup dlss"
            "rust-bindgen: setup mesa for nvidia (NVK)"
            "cbindgen: setup mesa for nvidia (NVK)"
            "llvm: setup mesa for nvidia (NVK) and intel (ANV), nouveau on clang-built kernels"
            "clang: setup mesa for nvidia (NVK) and intel (ANV), nouveau on clang-built kernels"
            "spirv-llvm-translator: setup mesa for nvidia (NVK) and intel (ANV)"
            "libelf: setup mesa for nvidia (NVK) and intel (ANV)"
            "linux-headers: setup nouveau (headers of the running kernel)"
            "xz: setup nouveau"
            "kmod: setup nouveau"
            "lld: setup nouveau on clang-built kernels"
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
source=("${_pkgname}::git+https://pengvin.radicle.garden/z2K8fticzSEZb5PF9YDFk2GHY3V3b.git#branch=main"
        "${_pkgname}.desktop"
        "${_pkgname}-title.desktop")
b2sums=("SKIP"
        "8e7c4b5240e35cbfc7c200ba082c0271ce07b78d40d50fbcf25690d2a3c897b0be1e82c8d535a7618efd702817a39f07d08039268628dbe7dc77db960288d55c"
        "2771f79d33de8ac065da679f666efa0bd76aada381966737e95cdeccffa831898fa81b6a2eeae10fefdfc02a9acb61bbc4acaece3bd97bf6d7d1cc2709566677")

pkgver(){
  cd "${_pkgname}"
  local _ver
  _ver=$(sed -n '/^\[workspace.package\]/,/^\[/s/^version = "\(.*\)"/\1/p' "Cargo.toml")
  printf "%s.r%s.g%s" "${_ver}" "$(git rev-list --count "HEAD")" "$(git rev-parse --short=7 "HEAD")"
}

prepare(){
  cd "${_pkgname}"
  # with rustup, rust-toolchain.toml selects the pinned toolchain
  cargo fetch --locked --target "${CARCH}-unknown-linux-gnu"
}

build(){
  cd "${_pkgname}"
  export CARGO_TARGET_DIR="target"
  # makepkg's RUSTFLAGS override .cargo/config.toml, which asks for target-cpu=native so we add it back
  export RUSTFLAGS="-C target-cpu=native ${RUSTFLAGS}"
  # skip the slint interpreter like install.sh
  cargo build --release --frozen -p "${_pkgname}" --no-default-features --features "launcher"
}

package(){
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
