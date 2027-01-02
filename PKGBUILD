# Maintainer: Jack Manning <eastarctica@gmail.com>

pkgname='reliq3d-studio-bin'
_pkgname='reliq3d-studio'
pkgver='1.2.0'
pkgrel='1'
pkgdesc='3D scanning studio for handheld scanners (official binary release)'
arch=('x86_64')
url='https://logicrenewed.com/reliq3d/'
license=('LicenseRef-proprietary')
depends=(
  'alsa-lib'
  'at-spi2-core'
  'cairo'
  'dbus'
  'expat'
  'gcc-libs'
  'glibc'
  'gtk3'
  'hicolor-icon-theme'
  'iproute2'
  'libcups'
  'libdrm'
  'libglvnd'
  'libidn2'
  'libnotify'
  'libusb'
  'libx11'
  'libxcb'
  'libxcomposite'
  'libxdamage'
  'libxext'
  'libxfixes'
  'libxkbcommon'
  'libxrandr'
  'mesa'
  'nspr'
  'nss'
  'openssl-3'
  'pango'
  'procps-ng'
  'systemd-libs'
  'xdg-utils'
  'zlib'
  'zstd'
)
optdepends=(
  'zenity: graphical status and error dialogs (preferred by the launcher over libnotify)'
  'nvidia-utils: NVIDIA GPU support for marker-free scanning and NIR'
  'blender: open .blend files in Assemble'
)
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!lto' '!debug')
install="${pkgname}.install"
source=("https://github.com/NotPandaMack/reliq3d-studio/releases/download/v${pkgver}/${_pkgname}_${pkgver}_amd64.deb")
sha256sums=('SKIP')

# Track the latest published GitHub release. makepkg runs pkgver() when defined;
# AUR helpers call it too, so the static pkgver above stays current automatically.
pkgver() {
  curl -fsSL "https://api.github.com/repos/NotPandaMack/reliq3d-studio/releases/latest" 2>/dev/null \
    | grep -m1 '"tag_name"' \
    | sed 's/.*"tag_name": *"\([^"]*\)".*/\1/' \
    | sed 's/^v//'
}

# Fetch the sha256 digest GitHub publishes for a release asset named $1.
_digest_for() {
  ASSET="$1" perl -ne 'my $a = quotemeta $ENV{ASSET}; print "$1\n" if /"name":"$a".*?"digest":"sha256:([0-9a-f]+)"/' \
    <<<"$(curl -fsSL "https://api.github.com/repos/NotPandaMack/reliq3d-studio/releases/tags/v${pkgver}" | tr -d ' \n')"
}

# sha256sums is 'SKIP' because the version (and so the filename) is only known
# at build time. Verify the .deb against the digest GitHub publishes for the
# release instead, so the package is still cryptographically verified.
prepare() {
  local asset="${_pkgname}_${pkgver}_amd64.deb"
  local want got
  want="$(_digest_for "${asset}")"
  if [[ -z "${want}" ]]; then
    error "could not fetch GitHub digest for ${asset}"
    return 1
  fi
  got="$(sha256sum "${srcdir}/${asset}" | cut -d' ' -f1)"
  if [[ "${got}" != "${want}" ]]; then
    error "checksum mismatch for ${asset}:"
    error "  expected: ${want}"
    error "  got:      ${got}"
    return 1
  fi
  msg "verified ${asset}: sha256 ${got}"
}

package() {
  local deb="${srcdir}/${_pkgname}_${pkgver}_amd64.deb"
  local data_tar

  # The .deb is an ar archive holding a zstd-compressed data tarball.
  data_tar="$(bsdtar -tf "${deb}" | grep -m1 '^data\.tar\.')"
  bsdtar -xf "${deb}" -C "${srcdir}" "${data_tar}"
  bsdtar -xf "${srcdir}/${data_tar}" -C "${pkgdir}"
  rm -f "${srcdir}/${data_tar}"

  # Arch packages keep udev rules in /usr/lib, not /etc.
  install -Dm644 "${pkgdir}/etc/udev/rules.d/99-reliq3d-scanners.rules" \
    "${pkgdir}/usr/lib/udev/rules.d/99-reliq3d-scanners.rules"
  rm -rf "${pkgdir}/etc"

  # The .deb marks Electron's sandbox helper setuid root. Arch relies on
  # unprivileged user namespaces instead, so ship it without setuid; the
  # install scriptlet restores setuid only on kernels that disable them.
  chmod 0755 "${pkgdir}/opt/reliq3d-studio/window/chrome-sandbox"

  # The app is proprietary; put the licence texts in the Arch standard place.
  install -Dm644 "${pkgdir}/opt/reliq3d-studio/legal/TERMS.md" \
    "${pkgdir}/usr/share/licenses/${pkgname}/TERMS.md"
  install -Dm644 "${pkgdir}/opt/reliq3d-studio/legal/PRIVACY.md" \
    "${pkgdir}/usr/share/licenses/${pkgname}/PRIVACY.md"
  install -Dm644 "${pkgdir}/opt/reliq3d-studio/legal/SECURITY.md" \
    "${pkgdir}/usr/share/licenses/${pkgname}/SECURITY.md"
  install -Dm644 "${pkgdir}/opt/reliq3d-studio/legal/THIRD-PARTY-NOTICES.txt" \
    "${pkgdir}/usr/share/licenses/${pkgname}/THIRD-PARTY-NOTICES.txt"
}
