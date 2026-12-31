# Maintainer: icyleaf <icyleaf.cn at gmail dot com>

pkgname=omawarden-app-bin
pkgver=0.8.0
pkgrel=1
pkgdesc="Omawarden desktop app for Bitwarden/Vaultwarden (prebuilt binary)"
arch=('x86_64' 'aarch64')
url="https://github.com/omawarden/omawarden-app"
license=('MIT')
depends=('gtk4' 'libsecret' 'wl-clipboard' 'omawarden-bin')
optdepends=(
  'libfido2: WebAuthn / Passkey / FIDO2 security key support'
  'polkit: Quick Unlock with system authentication'
)
# Naming sibling packages in conflicts lets pacman replace them cleanly on
# channel switches instead of failing with "exists in filesystem".
provides=('omawarden-app')
conflicts=('omawarden-app' 'omawarden-app-git-bin' 'omawarden-app-dev-bin')
install='omawarden-policy.install'
source_x86_64=("omawarden-app-0.8.0-x86_64.tar.gz::https://github.com/omawarden/omawarden-app/releases/download/v0.8.0/omawarden-app-0.8.0-x86_64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('3c5307564836376cbb2ddc3728f895c61d360691977f4a6fcac326a16ee065d9')
source_aarch64=("omawarden-app-0.8.0-aarch64.tar.gz::https://github.com/omawarden/omawarden-app/releases/download/v0.8.0/omawarden-app-0.8.0-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_aarch64=('aa2f968bb7717d36a4b1630fdf0f091aaeecac02e0e5a3fc71c955aa786ae1b9')

package() {
  local appdir
  appdir=$(find "${srcdir}" -maxdepth 1 -type d -name 'omawarden-app-*' | head -n 1)
  if [[ -z "${appdir}" ]]; then
    error "omawarden-app package directory not found"
  fi

  install -Dm755 "${appdir}/Omawarden" "${pkgdir}/usr/lib/omawarden-app/Omawarden"
  cp -a "${appdir}/nsh" "${pkgdir}/usr/lib/omawarden-app/nsh"
  # The shared tarball also carries the bundled daemon, but this package does
  # not install it. omawarden-bin owns /usr/bin/omawarden and the polkit
  # action, and one daemon version per machine is the point of the dependency.
  install -d "${pkgdir}/usr/bin"
  ln -s /usr/lib/omawarden-app/Omawarden "${pkgdir}/usr/bin/Omawarden"

  install -Dm644 "${appdir}/com.icyleaf.omawarden.desktop"     "${pkgdir}/usr/share/applications/com.icyleaf.omawarden.desktop"
  if [ -f "${appdir}/com.icyleaf.omawarden.svg" ]; then
    install -Dm644 "${appdir}/com.icyleaf.omawarden.svg"       "${pkgdir}/usr/share/icons/hicolor/scalable/apps/com.icyleaf.omawarden.svg"
  fi
  if [ -f "${appdir}/com.icyleaf.omawarden.png" ]; then
    install -Dm644 "${appdir}/com.icyleaf.omawarden.png"       "${pkgdir}/usr/share/icons/hicolor/1024x1024/apps/com.icyleaf.omawarden.png"
  fi
  # The polkit action belongs to the daemon, which is its subject, and
  # omawarden-bin already installs it. Installing it here too makes pacman
  # abort with a conflicting-files error.
  install -Dm644 "${appdir}/README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
