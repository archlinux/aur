# Maintainer: vmg

pkgname=alpha-harness
pkgver=2026.12.4
pkgrel=1
pkgdesc='Local research studio for the WorldQuant BRAIN platform (desktop launcher)'
arch=('x86_64')
url='https://github.com/residual-lab/alpha-harness'
# alpha-harness itself is MIT; the bundled uv binary is Apache-2.0 OR MIT.
license=('MIT' 'Apache-2.0 OR MIT')
depends=(
  'cairo'
  'dbus'
  'gcc-libs'
  'gdk-pixbuf2'
  'glib2'
  'glibc'
  'gtk3'
  'hicolor-icon-theme'
  'libayatana-appindicator' # dlopen()ed for the tray icon; closing the window keeps the app in the tray
  'libsoup3'
  'webkit2gtk-4.1'
)
options=('!strip' '!debug')
install="${pkgname}.install"
source=(
  "${pkgname}-${pkgver}.deb::${url}/releases/download/v${pkgver}/AlphaHarness-linux-amd64.deb"
  "LICENSE-${pkgver}::https://raw.githubusercontent.com/residual-lab/alpha-harness/v${pkgver}/LICENSE"
)
noextract=("${pkgname}-${pkgver}.deb")
sha256sums=('2da651fefcfd59eff74154ed2becce0ea612d74fb4a63ece213f23641d4bc40a'
            'ef320082f1c20ab28dd92dff80354669a43890174e6f827deb5a9bd8314a91d4')

prepare() {
  mkdir -p deb
  bsdtar -xOf "${pkgname}-${pkgver}.deb" 'data.tar.*' | bsdtar -xf - -C deb
}

package() {
  cd deb

  # The launcher looks for its bundled uv next to its own (resolved) executable,
  # so both live together in /usr/lib and only the launcher is linked into PATH.
  install -Dm755 usr/bin/alpha-harness    "${pkgdir}/usr/lib/${pkgname}/alpha-harness"
  install -Dm755 usr/bin/alpha-harness-uv "${pkgdir}/usr/lib/${pkgname}/alpha-harness-uv"
  install -dm755 "${pkgdir}/usr/bin"
  ln -s "/usr/lib/${pkgname}/alpha-harness" "${pkgdir}/usr/bin/alpha-harness"

  # Upstream ships "Alpha Harness.desktop"; give it a conventional, space-free name.
  install -Dm644 "usr/share/applications/Alpha Harness.desktop" \
    "${pkgdir}/usr/share/applications/${pkgname}.desktop"

  local icon
  for icon in usr/share/icons/hicolor/*/apps/alpha-harness.png; do
    install -Dm644 "${icon}" "${pkgdir}/${icon}"
  done

  install -Dm644 "${srcdir}/LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
