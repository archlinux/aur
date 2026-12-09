# Maintainer: George Alexiou <goten002@gmail.com>

pkgname=gnome-shell-extension-ai-usagebar
_uuid=ai-usagebar@wilfison
pkgver=1.14.0
pkgrel=1
pkgdesc="Show AI plan usage (Claude, Codex, OpenRouter and more) in the GNOME Shell top panel"
arch=('any')
url="https://github.com/wilfison/ai-usagebar"
license=('MIT')
depends=('gnome-shell>=1:47' 'libadwaita' 'libsecret' 'libsoup3')
makedepends=('gettext' 'glib2')
optdepends=('org.freedesktop.secrets: store API keys in the keyring instead of dconf')
checkdepends=('gjs')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('26faa7b9f0d7e29db1f56b4d39ac2990023eeb1c7c5a33a18757fff5a406cc9d')

build() {
  cd "ai-usagebar-${pkgver}"

  # Same artifacts `gnome-extensions pack` would produce: compiled schema + .mo catalogs.
  glib-compile-schemas --strict schemas/

  local po lang
  for po in po/*.po; do
    lang="$(basename "$po" .po)"
    install -d "locale/${lang}/LC_MESSAGES"
    msgfmt -o "locale/${lang}/LC_MESSAGES/${_uuid}.mo" "$po"
  done
}

check() {
  cd "ai-usagebar-${pkgver}"
  gjs -m tests/run.js
}

package() {
  cd "ai-usagebar-${pkgver}"
  local dest="${pkgdir}/usr/share/gnome-shell/extensions/${_uuid}"

  install -d "$dest"
  install -m644 -t "$dest" extension.js prefs.js metadata.json stylesheet.css
  cp -r --no-preserve=mode,ownership lib ui prefs icons schemas locale "$dest/"
  rm -f "$dest/icons/README.md"

  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
