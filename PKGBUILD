# Maintainer: Jorge Barroso <github@alias.230593.xyz>

pkgname=upload-assistant
_reponame=Upload-Assistant
pkgver=5.3
pkgrel=2
pkgdesc='Prepare media and upload it to private trackers and Usenet indexers (wastaken7 fork)'
arch=('any')
url='https://github.com/wastaken7/Upload-Assistant'
license=('LicenseRef-UAPL-1.0')

depends=(
  'ffmpeg'
  'mediainfo'
  'mkbrr'
  'python'
  'python-aiofiles'
  'python-anitopy'
  'python-argcomplete'
  'python-argon2-cffi'
  'python-babel'
  'python-bbcode'
  'python-beautifulsoup4'
  'python-bencode.py'
  'python-cachelib'
  'python-certifi'
  'python-cli-ui'
  'python-click'
  'python-cloudscraper'
  'python-cryptography'
  'python-defusedxml'
  'python-deluge-client'
  'python-ffmpeg-python'
  'python-flask'
  'python-flask-cors'
  'python-flask-limiter'
  'python-flask-session'
  'python-guessit'
  'python-httpx'
  'python-jinja'
  'python-langcodes'
  'python-lxml'
  'python-mutagen'
  'python-packaging'
  'python-pillow'
  'python-psutil'
  'python-pycountry'
  'python-pyimgbox'
  'python-pymupdf'
  'python-pyotp'
  'python-qbittorrent-api'
  'python-rarfile'
  'python-requests'
  'python-rich'
  'python-tmdbsimple'
  'python-torf'
  'python-transmission-rpc'
  'python-unidecode'
  'python-waitress'
)

optdepends=(
  'python-mobi: metadata extraction from MOBI ebooks'
  'unrar: extraction of RAR-based comic archives'
  '7zip: Usenet and game archive handling'
  'par2cmdline: PAR2 recovery data for Usenet uploads'
  'nyuu: Usenet posting backend'
  'dovi-tool: Dolby Vision plots'
  'hdr10plus-tool: HDR10+ plots'
)

source=(
  "${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz"
  'system-tools-and-config-mode.patch'
  'NOTICE'
  'upload-assistant.service'
  'webui.env.example'
)
sha256sums=('c406b9b2362de426e6c31002533d607e94e87741742d183b3572354ef20cd07f'
            '0c2cd792848ea2f555ae84552e13c9ade4aee805af2edb9b0b9327bfe29d5257'
            'be6e88de57cc1413424658d21a487c2c661af5cc7801be347e56b4f9fff50142'
            '9b107f51d8d84bdc8d5483bbe9f18e60835185bb31532d1fb9be92f477364dd9'
            '6572b5019aaab37c7951d5697cf58da32349bdee41489895afab3e7b2e5a843c')

prepare() {
  cd "${_reponame}-${pkgver}"

  patch --no-backup-if-mismatch -Np1 -i "$srcdir/system-tools-and-config-mode.patch"

  # When requirements.txt sits next to the application, it is compared against
  # the installed versions at every start, and any package missing from that
  # fully pinned list (transitive and test ones included) aborts the program.
  # Upstream's own wheel does not ship the file either.
  rm requirements.txt
}

build() {
  cd "${_reponame}-${pkgver}"

  # upload.py is started through a wrapper named "ua"
  cat > ua <<'EOF'
#!/bin/sh
exec /usr/bin/python /usr/lib/upload-assistant/upload.py "$@"
EOF

  local _shell
  for _shell in bash zsh fish; do
    register-python-argcomplete --shell "$_shell" ua > "ua.$_shell"
  done
}

check() {
  cd "${_reponame}-${pkgver}"

  local _home="$srcdir/check-home"
  rm -rf "$_home"
  install -Dm644 data/example_config.py "$_home/data/config.py"

  # Keep the application away from the builder's own configuration
  local -x HOME="$_home" UA_DATA_DIR="$_home" XDG_CONFIG_HOME="$_home/.config"
  local -x PYTHONDONTWRITEBYTECODE=1

  # Importing these pulls in the runtime dependencies
  python -c 'import upload, web_ui.server' > /dev/null
  python upload.py --help > /dev/null
}

package() {
  cd "${_reponame}-${pkgver}"

  # Upstream uses generic top-level module names (src, bin, data), so the
  # application lives in a private directory instead of site-packages.
  local _appdir="$pkgdir/usr/lib/$pkgname"
  install -d "$_appdir"
  cp -r --no-preserve=ownership bin data src web_ui upload.py "$_appdir/"
  find "$_appdir" -type d -name __pycache__ -exec rm -rf {} +
  rm -f "$_appdir"/web_ui/static/js/{.eslintrc.js,package.json,package-lock.json} \
    "$_appdir/web_ui/static/img/trackers/.gitkeep"

  python -m compileall -q -s "$pkgdir" -p / "$_appdir"
  python -O -m compileall -q -s "$pkgdir" -p / "$_appdir"

  install -Dm755 ua "$pkgdir/usr/bin/ua"

  install -Dm644 "$srcdir/upload-assistant.service" -t "$pkgdir/usr/lib/systemd/user/"
  install -Dm644 "$srcdir/webui.env.example" -t "$pkgdir/usr/share/doc/$pkgname/"

  install -Dm644 ua.bash "$pkgdir/usr/share/bash-completion/completions/ua"
  install -Dm644 ua.zsh "$pkgdir/usr/share/zsh/site-functions/_ua"
  install -Dm644 ua.fish "$pkgdir/usr/share/fish/vendor_completions.d/ua.fish"

  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  # Required by the license (sections 2 and 4.3) for modified versions
  install -Dm644 "$srcdir/NOTICE" "$pkgdir/usr/share/licenses/$pkgname/NOTICE"
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname/"
  cp -r --no-preserve=ownership docs "$pkgdir/usr/share/doc/$pkgname/"
}
