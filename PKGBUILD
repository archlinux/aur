# Maintainer: icyleaf <icyleaf.cn at gmail dot com>

pkgname=omawarden-app-git-bin
pkgver=0.6.0.dev.ddf999a
pkgrel=1
pkgdesc="Omawarden desktop app for Bitwarden/Vaultwarden (prebuilt development build)"
arch=('x86_64' 'aarch64')
url="https://github.com/omawarden/omawarden-app"
license=('MIT')
depends=('gtk4' 'libsecret' 'wl-clipboard' 'omawarden-bin')
optdepends=(
  'libfido2: WebAuthn / Passkey / FIDO2 security key support'
  'polkit: Quick Unlock with system authentication'
)
# The package was called omawarden-app-dev-bin before the rename. Naming the
# old package in conflicts makes pacman replace it on upgrade instead of
# failing with "exists in filesystem".
provides=('omawarden-app' 'omawarden-app-dev-bin')
conflicts=('omawarden-app' 'omawarden-app-dev-bin')
install='omawarden-policy.install'
source_x86_64=("omawarden-app-x86_64.tar.gz::https://github.com/omawarden/omawarden-app/releases/download/dev/omawarden-app-0.6.0-dev-x86_64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('c7c06fa33b78cf703b917ef0988bd593c693f95d64f98c264108c000c070115f')
source_aarch64=("omawarden-app-aarch64.tar.gz::https://github.com/omawarden/omawarden-app/releases/download/dev/omawarden-app-0.6.0-dev-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_aarch64=('d7736ec717ddebb808710f677db0f8df65cb8645e1595133447af67d83e0a12a')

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
  install -Dm644 "${appdir}/com.icyleaf.omawarden.png"     "${pkgdir}/usr/share/icons/hicolor/1024x1024/apps/com.icyleaf.omawarden.png"
  # The polkit action belongs to the daemon, which is its subject, and
  # omawarden-bin already installs it. Installing it here too makes pacman
  # abort with a conflicting-files error.
  install -Dm644 "${appdir}/README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
