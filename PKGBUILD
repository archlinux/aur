# Maintainer: Rocky☆Star <rocky-star22@outlook.com>

pkgname=redisee
pkgver=1.1.10
pkgrel=1
pkgdesc='Modern desktop Redis manager'
arch=('x86_64' 'aarch64')
url='https://redisee.com'
license=('LicenseRef-Redisee')
depends=(
  'dbus'
  'fontconfig'
  'glibc'
  'hicolor-icon-theme'
  'icu'
  'libglvnd'
  'libice'
  'libsm'
  'libx11'
  'libxcursor'
  'libxext'
  'libxi'
  'libxrandr'
  'openssl-3'
)
optdepends=(
  'gtk3: native GTK file dialog fallback'
  'krb5: GSSAPI/Kerberos authentication support'
  'vulkan-icd-loader: Vulkan rendering backend'
  'xdg-desktop-portal: native portal file dialogs and theme integration'
  'xdg-utils: open external links and files'
)
options=('!debug')
source=('LICENSE')
source_x86_64=("https://github.com/tiny-craft/redisee-app/releases/download/v${pkgver}/Redisee-${pkgver}-linux-amd64.deb")
source_aarch64=("https://github.com/tiny-craft/redisee-app/releases/download/v${pkgver}/Redisee-${pkgver}-linux-arm64.deb")
sha256sums=('3fb458166b6f4326d69c95dbc2e5c2b18fdaedee16278e07a850214dc39489f2')
sha256sums_x86_64=('9b3e3f198eacf3ff400e72ef04524299d615473ba52b58906fb307531b8ede98')
sha256sums_aarch64=('7b237c2283682d2bc2b3c403667e8adf93357fb7835c36be87674c259a88e73b')

package() {
  bsdtar --no-same-owner -xf "${srcdir}"/data.tar.* -C "${pkgdir}"

  install -dm755 "${pkgdir}/usr/lib" "${pkgdir}/usr/bin"
  mv "${pkgdir}/opt/redisee" "${pkgdir}/usr/lib/redisee"
  rmdir "${pkgdir}/opt"

  rm -f "${pkgdir}/usr/lib/redisee"/*.pdb
  chmod 755 "${pkgdir}/usr/lib/redisee"/*.so

  ln -sf /usr/lib/redisee/Redisee "${pkgdir}/usr/bin/redisee"

  local desktop="${pkgdir}/usr/share/applications/redisee.desktop"
  grep -Eq '^Exec=/opt/redisee/Redisee([[:space:]]|$)' "${desktop}"
  sed -i 's|^Exec=/opt/redisee/Redisee|Exec=/usr/bin/redisee|' "${desktop}"

  install -Dm644 "${srcdir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
