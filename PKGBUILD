# Maintainer: Moins Technologies Inc. <https://github.com/Moins-Technologies-Inc>

pkgname=ouromail-git
_pkgname=ouromail
pkgver=0.16.0.r5534.gae598d59
pkgrel=1
pkgdesc="OuroMail: mail, calendar, contacts and tasks (MailCraft with Ouro theme, offline proofing, and Outlook signature import — rolling ouromail/main)"
arch=('x86_64')
url="https://github.com/Moins-Technologies-Inc/OuroMail"
license=('MIT' 'Apache-2.0')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'curl' 'libxkbcommon' 'libxkbcommon-x11' 'libglvnd')
optdepends=(
  'wayland: run natively on a Wayland compositor'
  'libx11: run on X11'
  'libxcursor: cursor themes on X11'
  'libxi: input events on X11'
  'xdg-utils: open attachments and links with the desktop opener'
  'xdg-desktop-portal: native file dialogs and desktop integration'
  'java-runtime>=17: local LanguageTool grammar proofreading server'
  'hunspell: offline spell-check dictionaries (with a language pack such as hunspell-en_us)'
)
makedepends=('cargo' 'git')
provides=('ouromail')
conflicts=('ouromail')
source=("${_pkgname}::git+https://github.com/Moins-Technologies-Inc/OuroMail.git#branch=ouromail/main")
sha512sums=('SKIP')
options=('!lto' '!debug')

_icons=(512 256 128 64 48 32 24 16)

pkgver() {
  cd "${_pkgname}"
  local upstreamver revcount short
  upstreamver=$(sed -n 's/^version = "\(.*\)"/\1/p' Cargo.toml | head -n 1)
  revcount=$(git rev-list --count HEAD)
  short=$(git rev-parse --short=8 HEAD)
  printf '%s.r%s.g%s' "${upstreamver}" "${revcount}" "${short}"
}

prepare() {
  cd "${_pkgname}"
  # rustup users build with stable; Arch's plain cargo ignores this.
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_HOME="${CARGO_HOME:-$srcdir/cargo-home}"
  cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
  cd "${_pkgname}"
  export RUSTUP_TOOLCHAIN=stable
  # Keep the build directory out of the binaries' embedded paths.
  export RUSTFLAGS="${RUSTFLAGS:-} --remap-path-prefix=$srcdir=/usr/src/debug/$pkgname"
  export CARGO_HOME="${CARGO_HOME:-$srcdir/cargo-home}"
  export CARGO_TARGET_DIR="${CARGO_TARGET_DIR:-$srcdir/target}"
  export CARGO_PROFILE_RELEASE_LTO=thin
  export CARGO_PROFILE_RELEASE_CODEGEN_UNITS=1
  export CARGO_PROFILE_RELEASE_OPT_LEVEL=3
  export MAILCRAFT_BUILD_SHA="$(git rev-parse --short=8 HEAD)"
  cargo build --frozen --release -p mailcraft -p mailcraft-cli
}

package() {
  cd "${_pkgname}"
  local target_dir="${CARGO_TARGET_DIR:-$srcdir/target}"
  install -Dm0755 "${target_dir}/release/mailcraft" "${pkgdir}/usr/bin/ouromail"
  install -Dm0755 "${target_dir}/release/mailcraft-cli" "${pkgdir}/usr/bin/ouromail-cli"
  install -Dm0644 -t "${pkgdir}/usr/share/applications/" packaging/linux/tech.moins.ouromail.desktop
  install -Dm0644 -t "${pkgdir}/usr/share/mime/packages/" packaging/linux/tech.moins.ouromail.mime.xml
  local s dim
  for s in "${_icons[@]}"; do
    dim="${s}x${s}"
    install -Dm0644 -t "${pkgdir}/usr/share/icons/hicolor/${dim}/apps/" \
      "assets/app-icon/hicolor/${dim}/apps/tech.moins.ouromail.png"
  done
  install -Dm0644 -t "${pkgdir}/usr/share/licenses/${pkgname}/" LICENSE-APACHE LICENSE-MIT
  # Apache-2.0 NOTICE and the built-in en_US dictionary's copyright notice (SCOWL and the
  # Ispell affix file), which upstream's own packages ship beside the binary since 0.16.0.
  install -Dm0644 -t "${pkgdir}/usr/share/licenses/${pkgname}/" NOTICE
  install -Dm0644 assets/dictionaries/en_US/README_en_US.txt \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-en_US-dictionary.txt"
}
