# Maintainer: Vitaliy VVS Star <vitaliy <dot> star <at> Gmail-DOT-Com>


pkgname=horizon-news-radar-git
pkgver=r442.3c489ac4
pkgrel=1
pkgdesc="AI-powered news radar that builds daily briefings from RSS, Hacker News, Reddit and more"
arch=('x86_64' 'aarch64')
url="https://github.com/Thysrael/Horizon"
license=('MIT')
depends=('python')
makedepends=('git' 'uv')
provides=('horizon-news-radar')
conflicts=('horizon-news-radar')
backup=('etc/horizon/horizon.env')
install=horizon-news-radar.install
source=(
  'Horizon::git+https://github.com/Thysrael/Horizon.git'
  'horizon-launcher'
  'horizon.env'
)
sha256sums=('SKIP'
            '64071587b3773111d7f41cddd3b3a4f55b66586e795b86814ca36d2ab7c40e41'
            '6f8161bd57ea84f4d54adb630deed9f23dd429a9e751ee6d46475209afc6132b')

pkgver() {
  cd "$srcdir/Horizon"
  printf 'r%s.%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

build() {
  cd "$srcdir/Horizon"

  # Keep uv out of $HOME and off downloaded interpreters: build against Arch's python.
  export UV_CACHE_DIR="$srcdir/.uv-cache"
  export UV_PYTHON_DOWNLOADS=never
  export UV_PROJECT_ENVIRONMENT="$srcdir/venv"

  uv sync --frozen --no-dev --no-editable --python /usr/bin/python
}

package() {
  cd "$srcdir/Horizon"

  # Bundled venv: upstream pins its dependency tree in uv.lock, and most deps
  # (anthropic, openai, google-genai, mcp, ddgs, trafilatura, ...) are not packaged.
  install -d "$pkgdir/opt/horizon"
  cp -a "$srcdir/venv" "$pkgdir/opt/horizon/venv"
  rm -f "$pkgdir/opt/horizon/venv/.lock"
  sed -i "1s|.*|#!/opt/horizon/venv/bin/python|" "$pkgdir"/opt/horizon/venv/bin/horizon*

  install -Dm755 "$srcdir/horizon-launcher" "$pkgdir/usr/share/horizon/horizon-launcher"
  install -d "$pkgdir/usr/bin"
  for cmd in horizon horizon-wizard horizon-chatgpt horizon-mcp horizon-webhook horizon-wechat; do
    ln -s /usr/share/horizon/horizon-launcher "$pkgdir/usr/bin/$cmd"
  done

  install -Dm644 data/config.example.json "$pkgdir/usr/share/horizon/config.example.json"
  install -Dm644 data/presets.json "$pkgdir/usr/share/horizon/presets.json"
  install -Dm644 "$srcdir/horizon.env" "$pkgdir/etc/horizon/horizon.env"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
