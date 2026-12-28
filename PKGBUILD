# Maintainer: Braulio Oliveira <brauliobo@gmail.com>

pkgname=ugram-git
pkgver=1.0.0.r5833.g067f4bb
pkgrel=1
pkgdesc='Multi-modal Telegram desktop client (Web K fork with X, WhatsApp, Reddit tabs and sharing bridge)'
arch=('any')
url='https://github.com/brauliobo/ugram'
license=('GPL-3.0-only')
depends=('electron')
makedepends=('git' 'nodejs>=22' 'pnpm')
provides=('ugram')
conflicts=('ugram')
source=(
  "git+${url}.git"
  'ugram.sh'
  'ugram.desktop'
)
sha256sums=(
  'SKIP'
  '73153bdc1acb8eb1c26e1177569482ee64358ec4b95c109ead523a8b222173bb'
  '719d1ae635b15382551f7bbfac8f76d8c5d4a1396651892e38fef33b592b56c8'
)

pkgver() {
  cd "${srcdir}/ugram"
  printf '1.0.0.r%s.g%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

build() {
  cd "${srcdir}/ugram"
  ELECTRON_SKIP_BINARY_DOWNLOAD=1 PLAYWRIGHT_SKIP_BROWSER_DOWNLOAD=1 pnpm install --frozen-lockfile --ignore-scripts
  NO_SOURCEMAP=1 pnpm run build
}

package() {
  cd "${srcdir}/ugram"

  install -dm755 "${pkgdir}/usr/lib/ugram/electron"
  install -Dm644 package.json "${pkgdir}/usr/lib/ugram/package.json"

  for file in electron/*.js; do
    case "$file" in
      *.test.js) continue ;;
    esac
    install -Dm644 "$file" "${pkgdir}/usr/lib/ugram/${file}"
  done

  cp -r dist "${pkgdir}/usr/lib/ugram/dist"
  find "${pkgdir}/usr/lib/ugram/dist" -type f -name '*.map' -delete

  install -Dm755 "${srcdir}/ugram.sh" "${pkgdir}/usr/bin/ugram"
  install -Dm644 "${srcdir}/ugram.desktop" "${pkgdir}/usr/share/applications/ugram.desktop"
  install -Dm644 public/assets/img/android-chrome-192x192.png \
    "${pkgdir}/usr/share/icons/hicolor/192x192/apps/ugram.png"
  install -Dm644 public/assets/img/favicon-32x32.png \
    "${pkgdir}/usr/share/icons/hicolor/32x32/apps/ugram.png"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
