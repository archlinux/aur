# Maintainer: David Kantun <dkantun@gmail.com>

pkgname=libria
pkgver=2.6.0
pkgrel=1
pkgdesc="Application for professional book creation and typesetting — book editor and layout tool with real-time preview, EPUB/DOCX/PDF export, spell checking, offline thesaurus, and offline voice dictation"
arch=('x86_64')
url="https://github.com/Gargadon/libria"
license=('AGPL-3.0-only')
depends=('webkit2gtk-4.1' 'gtk3' 'openssl' 'libsecret' 'ghostscript' 'nodejs' 'nss' 'alsa-lib' 'vosk-api')
makedepends=('bun' 'rust' 'npm' 'python' 'pkgconf')
provides=("${pkgname}")
# Keep Chromium's shipped executables intact. GCC LTO objects from ring cannot be linked by Rust's lld linker.
options=('!lto' '!strip' '!debug')
source=("${url}/archive/v${pkgver}.tar.gz" 'vivliostyle-csp.patch')
sha256sums=('8db3c67720c53cb8c5bbd9aa164e0bc6207f3343fd767dd5b63a2f4c731d04e1'
            'cc1ab2feba278b2c7dbb62d0f617b487e9d168501b8bb9a3291e75ca4fe1faf3')

prepare() {
  cd "${srcdir}/libria-${pkgver}"
  # Release archives may use CRLF; the packaging patches use LF.
  python - <<'PY'
from pathlib import Path
path = Path('src-tauri/src/main.rs')
path.write_bytes(path.read_bytes().replace(b'\r\n', b'\n'))
PY
  patch -Np1 -i "${srcdir}/vivliostyle-csp.patch"
  bun install --frozen-lockfile
}

build() {
  cd "${srcdir}/libria-${pkgver}"
  # Use Arch Vosk; bundle all six small language models at build time.
  LIBRIA_VOSK_SYSTEM_ENGINE=1 bun run tauri:build -- --no-bundle
}

check() {
  cd "${srcdir}/libria-${pkgver}"
  node scripts/smoke-pdf-runtime.mjs
  # All six models must load offline with the Vosk library supplied by Arch.
  test ! -d build/tauri-resources/vosk/engine || return 1
  test ! -d build/tauri-resources/vosk/host || return 1
  src-tauri/target/release/libria --verify-dictation-resources build/tauri-resources/vosk
}

package() {
  cd "${srcdir}/libria-${pkgver}"

  # Aplicación
  install -Dm755 src-tauri/target/release/libria "${pkgdir}/usr/bin/libria"
  # Tauri resolves Linux resources using productName, whose spelling is "Libria".
  local _runtime="${pkgdir}/usr/lib/Libria/runtime"
  install -dm755 "${_runtime}"
  # Use system Node and Vosk. Keep the bundled Chromium PDF runtime.
  tar -C build/tauri-resources --exclude='./node' \
    --exclude='./vosk/engine' --exclude='./vosk/host' -cf - . | tar --no-same-owner -C "${_runtime}" -xf -
  # Keep installed resources readable and traversable by normal users.
  chmod -R u=rwX,go=rX "${_runtime}"
  ln -s /usr/bin/node "${_runtime}/node"

  # Desktop entry
  install -dm755 "${pkgdir}/usr/share/applications"
  cat > "${pkgdir}/usr/share/applications/libria.desktop" << 'DESKTOP'
[Desktop Entry]
Name=Libria
Comment=Professional book editor and typesetter
Exec=/usr/bin/libria %F
Icon=libria
Terminal=false
Type=Application
MimeType=application/x-libria;
Categories=Office;WordProcessor;Development;
StartupWMClass=Libria
DESKTOP

  # Icono
  install -Dm644 build/icon.png "${pkgdir}/usr/share/icons/hicolor/256x256/apps/libria.png"

  # Asociación de archivos .libria
  install -dm755 "${pkgdir}/usr/share/mime/packages"
  cat > "${pkgdir}/usr/share/mime/packages/libria.xml" << 'MIME'
<?xml version="1.0" encoding="UTF-8"?>
<mime-info xmlns="http://www.freedesktop.org/standards/shared-mime-info">
  <mime-type type="application/x-libria">
    <comment>Libria Document</comment>
    <glob pattern="*.libria"/>
    <icon name="libria"/>
  </mime-type>
</mime-info>
MIME

  # Licencias
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/libria/LICENSE"
  cp -a build/licenses/. "${pkgdir}/usr/share/licenses/libria/"
}
