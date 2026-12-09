pkgname=zaptide-bin
pkgver=1.0.0
pkgrel=1
pkgdesc="Native WhatsApp client built with GTK4 and libadwaita (upstream binary)"
arch=('x86_64')
url="https://github.com/luminusOS/zaptide"
license=('MIT')
depends=(
  'alsa-lib'
  'bubblewrap'
  'cairo'
  'fontconfig'
  'gcc-libs'
  'glib2'
  'glibc'
  'glycin'
  'graphene'
  'gst-plugins-base'
  'gst-plugins-good'
  'gstreamer'
  'gtk4>=4.14'
  'libadwaita>=1.10'
  'libseccomp'
  'pango'
)
makedepends=('gettext')
optdepends=(
  'gst-libav: additional video codecs'
  'org.freedesktop.secrets: store the archive encryption key'
  'xdg-desktop-portal: desktop integration and attachment selection'
)
provides=("zaptide=${pkgver}")
conflicts=('zaptide' 'zaptide-git')
options=('!debug' '!strip')
source=(
  "org.luminusos.ZapTide-${pkgver}.metainfo.xml::https://raw.githubusercontent.com/luminusOS/zaptide/v${pkgver}/packaging/flatpak/org.luminusos.ZapTide.metainfo.xml"
  "${url}/releases/download/v${pkgver}/zaptide-v${pkgver}-x86_64-linux-gnu.tar.gz"
)
sha256sums=('4324f5052c622065549f237b97228d0eba147510157264855b5a95280a314b89'
            '09e6743da17fd5c2cddea6fe694e158c8ac21f3fc9b8d006e1a96451374ef4a7')

# Use the native archive, which contains no bundled shared libraries or launcher.
# SQLCipher, OpenSSL and libopus are statically linked by upstream.
build() {
  cd "zaptide-v${pkgver}-${CARCH}-linux-gnu"
  local lang
  for lang in $(cat po/LINGUAS); do
    msgfmt -o "po/${lang}.mo" "po/${lang}.po"
  done
}

package() {
  cd "zaptide-v${pkgver}-${CARCH}-linux-gnu"
  install -Dm755 zaptide "${pkgdir}/usr/bin/zaptide"
  install -Dm644 data/org.luminusos.ZapTide.desktop \
    "${pkgdir}/usr/share/applications/org.luminusos.ZapTide.desktop"
  sed -i 's/^Icon=zaptide$/Icon=org.luminusos.ZapTide/' \
    "${pkgdir}/usr/share/applications/org.luminusos.ZapTide.desktop"
  install -Dm644 data/icons/zaptide.svg \
    "${pkgdir}/usr/share/icons/hicolor/scalable/apps/org.luminusos.ZapTide.svg"
  local icon lang
  for icon in zaptide-symbolic zaptide-unread-symbolic; do
    install -Dm644 "data/icons/${icon}.svg" \
      "${pkgdir}/usr/share/icons/hicolor/symbolic/apps/${icon/zaptide/org.luminusos.ZapTide}.svg"
  done
  for lang in $(cat po/LINGUAS); do
    install -Dm644 "po/${lang}.mo" \
      "${pkgdir}/usr/share/locale/${lang}/LC_MESSAGES/zaptide.mo"
  done
  install -Dm644 "${srcdir}/org.luminusos.ZapTide-${pkgver}.metainfo.xml" \
    "${pkgdir}/usr/share/metainfo/org.luminusos.ZapTide.metainfo.xml"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
