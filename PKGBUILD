pkgname=chatgtk_client-git
pkgver=0.4.1.g9bb6ee1
pkgrel=1
pkgdesc="GTK3 client for OpenAI, Gemini, Grok and Claude APIs with voice and tools"
arch=('any')
url="https://github.com/rabfulton/ChatGTK"
license=('MIT')
depends=(
  'python'
  'python-openai>=1.66.0'
  'python-gobject'
  'python-sounddevice'
  'python-soundfile'
  'python-numpy'
  'python-websockets>=12.0'
  'python-requests>=2.0.0'
  'gdk-pixbuf2'
  'glib2'
  'gtk3'
  'gtksourceview4'
  'hicolor-icon-theme'
  'pango'
)
makedepends=('git')
optdepends=(
  'texlive-latexrecommended: LaTeX support for math rendering'
  'texlive-fontsrecommended: Fonts for LaTeX math rendering'
  'texlive-latexextra: Additional LaTeX packages for PDF export'
  'texlive-xetex: XeLaTeX engine for PDF export'
  'ttf-dejavu: Fonts for PDF export'
  'beets: Music library management for the music control tool'
  'mpv: Default player for music playback'
  'playerctl: MPRIS control for music playback'
  'poppler: PDF document import'
  'tesseract: OCR document import (also requires poppler and language data)'
  'tesseract-data-eng: English language data for the default OCR pipeline'
  'python-keyring: Store API keys in the system keyring'
  'python-qdrant-client: Semantic memory feature'
  'python-sentence-transformers: Local embeddings for memory (optional if using hosted embeddings)'
)
provides=('chatgtk_client')
conflicts=('chatgtk_client')
# Follow upstream's default branch; release tags only determine the version name.
source=("git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd "$srcdir/ChatGTK"
  local description
  # Windows releases have a separate version sequence and must not set pkgver.
  if description=$(git describe --tags --long --exclude '*_windows' 2>/dev/null); then
    printf '%s\n' "$description" | sed 's/^v//' | tr '-' '.'
  else
    printf '0.0.0.r%s.g%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
  fi
}

package() {
  cd "$srcdir/ChatGTK"

  # Install Python sources and assets into /usr/lib/${pkgname%-git}
  local appname=${pkgname%-git}
  local appdir="$pkgdir/usr/lib/$appname"

  # Include new modules, subpackages and voice previews from the latest checkout.
  # Only use tracked files so local previews and caches cannot enter the package.
  local file
  while IFS= read -r -d '' file; do
    install -Dm644 "$file" "$appdir/${file#src/}"
  done < <(git ls-files -z -- 'src/*.py' 'src/*.png' 'src/*.wav')

  # Launcher script in /usr/bin
  install -d "$pkgdir/usr/bin"
  cat >"$pkgdir/usr/bin/$appname" <<EOF
#!/usr/bin/env bash
exec python -u /usr/lib/$appname/ChatGTK.py "\$@"
EOF
  chmod 755 "$pkgdir/usr/bin/$appname"

  # Desktop entry for menus
  install -d "$pkgdir/usr/share/applications"
  cat >"$pkgdir/usr/share/applications/chatgtk.desktop" <<'EOF'
[Desktop Entry]
Type=Application
Name=ChatGTK
Comment=GTK client for OpenAI, Gemini, Grok and Claude APIs
Exec=chatgtk_client
Icon=chatgtk
Categories=Network;Chat;
Terminal=false
StartupNotify=true
Keywords=chat;ai;gpt;openai;gemini;grok;claude;
EOF

  # Icon in hicolor theme
  install -d "$pkgdir/usr/share/icons/hicolor/64x64/apps"
  install -m644 src/"icon.png" "$pkgdir/usr/share/icons/hicolor/64x64/apps/chatgtk.png"

  # Install license file for MIT license compliance
  install -d "$pkgdir/usr/share/licenses/$pkgname"
  install -m644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}

