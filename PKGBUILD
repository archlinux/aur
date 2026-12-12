# Maintainer: Vibex <maintainers@vibex.dev>
#
# Prebuilt Nightly package: this PKGBUILD installs the daily Linux .deb that
# https://github.com/vibex-ai/vibex-nightly publishes. It never builds Vibex
# from source, so the AUR package name carries the mandatory -bin suffix.
#
# The nightly workflow (.github/workflows/nightly-release.yml) rewrites _tag,
# _license_ref, pkgver, and the checksums and pushes the result to the AUR.

pkgname=vibex-nightly-bin
_tag=0.1.15-nightly.1.20261212
_license_ref=d066c58734c1876dc827cc1fd5a5c421d3d3ca84
pkgver=0.1.15.nightly.1.20261212
pkgrel=1
pkgdesc='Local-first AI coding workbench (Nightly): Agent sessions, Git, terminals, and previews'
arch=('x86_64' 'aarch64')
url='https://github.com/vibex-ai/vibex'
license=('AGPL-3.0-or-later')
depends=(
  'dbus'
  'fontconfig'
  'gcc-libs'
  'glib2'
  'glibc'
  'gtk3'
  'libxcb'
  'libxkbcommon'
  'libxkbcommon-x11'
  'vulkan-icd-loader'
)
optdepends=(
  'git: version control, worktrees, and diff review'
  'nodejs: managed ACP Agent installs'
  'npm: managed ACP Agent installs'
  'chromium: embedded browser surface'
)
provides=("vibex=$pkgver")
conflicts=('vibex' 'vibex-bin')
options=('!strip' '!debug')

_gh="https://github.com/vibex-ai/vibex-nightly/releases/download/v${_tag}"
_pkg="vibex-${_tag}-linux"

source_x86_64=(
  "${_pkg}-x86_64-deb.deb::${_gh}/${_pkg}-x86_64-deb.deb"
  "vibex-${_tag}-LICENSE::https://raw.githubusercontent.com/vibex-ai/vibex/${_license_ref}/LICENSE"
)
source_aarch64=(
  "${_pkg}-aarch64-deb.deb::${_gh}/${_pkg}-aarch64-deb.deb"
  "vibex-${_tag}-LICENSE::https://raw.githubusercontent.com/vibex-ai/vibex/${_license_ref}/LICENSE"
)
sha256sums_x86_64=(
  'bd9b81f4777049f41b69ac81c599da7a6ac90b33a78b02982325a5fd956c9603'
  '0d96a4ff68ad6d4b6f1f30f713b18d5184912ba8dd389f86aa7710db079abcb0'
)
sha256sums_aarch64=(
  '11e28a829b7a54922220b52b24d6c2fd9b97dbceae0ad93b4f52ad686b18424d'
  '0d96a4ff68ad6d4b6f1f30f713b18d5184912ba8dd389f86aa7710db079abcb0'
)

prepare() {
  local src
  src="$(find "${srcdir}" -maxdepth 1 -name '*.deb' -print -quit)"
  if [[ -z "${src}" ]]; then
    echo 'the nightly release .deb is missing from the source array' >&2
    return 1
  fi

  install -d "${srcdir}/deb" "${srcdir}/pkg"
  bsdtar -xf "${src}" -C "${srcdir}/deb"

  local payload
  payload="$(find "${srcdir}/deb" -maxdepth 1 -name 'data.tar.*' -print -quit)"
  if [[ -z "${payload}" ]]; then
    echo 'the .deb carries no data archive' >&2
    return 1
  fi
  bsdtar -xf "${payload}" -C "${srcdir}/pkg"

  for binary in vibex-desktop vibex vibex-tui; do
    if [[ ! -x "${srcdir}/pkg/usr/bin/${binary}" ]]; then
      echo "the .deb payload is missing usr/bin/${binary}" >&2
      return 1
    fi
  done
}

package() {
  install -Dm755 "${srcdir}/pkg/usr/bin/vibex-desktop" "${pkgdir}/usr/bin/vibex-desktop"
  install -Dm755 "${srcdir}/pkg/usr/bin/vibex" "${pkgdir}/usr/bin/vibex"
  install -Dm755 "${srcdir}/pkg/usr/bin/vibex-tui" "${pkgdir}/usr/bin/vibex-tui"

  if [[ -d "${srcdir}/pkg/usr/lib/vibex-desktop" ]]; then
    install -d "${pkgdir}/usr/lib"
    cp -a "${srcdir}/pkg/usr/lib/vibex-desktop" "${pkgdir}/usr/lib/"
  fi

  if [[ -d "${srcdir}/pkg/usr/share/icons/hicolor" ]]; then
    install -d "${pkgdir}/usr/share/icons"
    cp -a "${srcdir}/pkg/usr/share/icons/hicolor" "${pkgdir}/usr/share/icons/"
  fi

  install -Dm644 /dev/stdin "${pkgdir}/usr/share/applications/dev.vibex.desktop.desktop" <<'EOF'
[Desktop Entry]
Type=Application
Name=Vibex
GenericName=AI Coding Workbench
Comment=Local-first AI coding workbench: Agent sessions, Git, terminals, and previews
Exec=vibex-desktop %U
TryExec=vibex-desktop
Icon=vibex-desktop
Terminal=false
StartupWMClass=dev.vibex.desktop
Categories=Development;Utility;
Keywords=ai;agent;coding;git;editor;terminal;
EOF

  install -Dm644 "${srcdir}/vibex-${_tag}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
