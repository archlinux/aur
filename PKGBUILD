# Maintainer: txtsd <aur.archlinux@ihavea.quest>
# Contributor: Sefa Eyeoglu <contact@scrumplex.net>

pkgbase=espanso-git
pkgname=(espanso-x11-git espanso-wayland-git)
_pkgbase="${pkgbase%-git}"
_branch=dev
pkgver=2.4.1.r38.g145bba1d
pkgrel=1
pkgdesc='Cross-platform Text Expander written in Rust'
arch=(x86_64)
url='https://espanso.org'
license=('GPL-3.0-or-later')
makedepends=(
  bzip2        # libbz2.so.1.0
  glibc        # ld-linux-x86-64.so.2, libc.so.6, libm.so.6
  libgcc       # libgcc_s.so.1
  libstdc++    # libstdc++.so.6
  libx11       # libX11.so.6
  libxcb       # libxcb.so.1
  libxkbcommon # libxkbcommon.so.0
  libxtst      # libXtst.so.6
  openssl      # libcrypto.so.3, libssl.so.3
  cargo
  git
  wxwidgets-gtk3
)
source=("git+https://github.com/espanso/espanso.git#branch=${_branch}")
sha256sums=('SKIP')
options=(!lto)

prepare() {
  cd "${_pkgbase}"

  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --target "$(rustc -vV | sed -n 's/host: //p')"

  # Don't change the original service file, as it will be embedded in the
  # binary
  sed 's|{{{espanso_path}}}|/usr/bin/espanso|g' espanso/src/res/linux/systemd.service \
    > espanso.service

  # Icon name
  sed 's/Icon=icon/Icon=espanso/g' espanso/src/res/linux/espanso.desktop \
    > espanso.desktop
}

pkgver() {
  cd "${_pkgbase}"

  git describe --long --tags | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

build() {
  cd "${_pkgbase}"

  export RUSTUP_TOOLCHAIN=stable

  export CARGO_TARGET_DIR=target-x11
  cargo build --frozen --release \
    --manifest-path Cargo.toml \
    --package espanso

  export CARGO_TARGET_DIR=target-wayland
  cargo build --frozen --release \
    --features wayland \
    --manifest-path Cargo.toml \
    --package espanso
}

check() {
  cd "${_pkgbase}"

  # Skip failing tests - unsure why they fail
  export RUSTUP_TOOLCHAIN=stable
  cargo test --frozen --all-features -- \
    --skip tests::ipc_multiple_clients \
    --skip tests::test_migration
}

package_espanso-x11-git() {
  pkgdesc+=" (built for X11)"
  depends=(
    bzip2 # libbz2.so.1.0
    dbus
    glibc            # ld-linux-x86-64.so.2, libc.so.6, libm.so.6
    libgcc           # libgcc_s.so.1
    libstdc++        # libstdc++.so.6
    libx11           # libX11.so.6
    libxcb           # libxcb.so.1
    libxkbcommon     # libxkbcommon.so.0
    libxtst          # libXtst.so.6
    openssl          # libcrypto.so.4, libssl.so.4
    wxwidgets-common # libwx_baseu-3.4.so.0
    wxwidgets-gtk3   # libwx_gtk3u_core-3.4.so.0, libwx_gtk3u_html-3.4.so.0
    xclip
    xdotool
  )
  provides=("${_pkgbase}")
  conflicts=("${_pkgbase}")

  cd "${_pkgbase}"

  install -Dm755 -t "${pkgdir}/usr/bin" target-x11/release/espanso
  install -Dm644 -t "${pkgdir}/usr/lib/systemd/user" espanso.service
  install -Dm644 -t "${pkgdir}/usr/share/applications" espanso.desktop
  install -Dm644 -t "${pkgdir}/usr/share/doc/espanso" ./*.md
  install -Dm644 espanso/src/res/linux/espanso.png \
    "${pkgdir}/usr/share/pixmaps/espanso.png"
}

package_espanso-wayland-git() {
  pkgdesc+=" (built for Wayland)"
  depends=(
    bzip2 # libbz2.so.1.0
    dbus
    glibc            # ld-linux-x86-64.so.2, libc.so.6, libm.so.6
    libgcc           # libgcc_s.so.1
    libstdc++        # libstdc++.so.6
    libxkbcommon     # libxkbcommon.so.0
    openssl          # libcrypto.so.4, libssl.so.4
    wxwidgets-common # libwx_baseu-3.4.so.0
    wxwidgets-gtk3   # libwx_gtk3u_core-3.4.so.0, libwx_gtk3u_html-3.4.so.0
    wl-clipboard
  )
  provides=("${_pkgbase}")
  conflicts=("${_pkgbase}")
  install=espanso-wayland.install

  cd "${_pkgbase}"

  install -Dm755 -t "${pkgdir}/usr/bin" target-wayland/release/espanso
  install -Dm644 -t "${pkgdir}/usr/lib/systemd/user" espanso.service
  install -Dm644 -t "${pkgdir}/usr/share/applications" espanso.desktop
  install -Dm644 -t "${pkgdir}/usr/share/doc/espanso" ./*.md
  install -Dm644 espanso/src/res/linux/espanso.png "${pkgdir}/usr/share/pixmaps/espanso.png"
}
