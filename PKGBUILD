# Maintainer: Will Handley <wh260@cam.ac.uk> (aur.archlinux.org/account/wjhandley)

_appname="Codex-Proxy"
pkgname=codex-proxy-bin
pkgver=2.1.27
pkgrel=1
pkgdesc="Local proxy exposing ChatGPT Codex Responses API as OpenAI/Anthropic/Gemini-compatible endpoints"
arch=('x86_64')
url="https://github.com/icebear0828/codex-proxy"
license=('LicenseRef-codex-proxy-non-commercial')
depends=('fuse2' 'zlib')
provides=('codex-proxy')
conflicts=('codex-proxy')
options=(!strip !debug)
source=("$_appname-$pkgver-linux-x86_64.AppImage::$url/releases/download/v$pkgver/$_appname-$pkgver-linux-x86_64.AppImage"
        "LICENSE-$pkgver::https://raw.githubusercontent.com/icebear0828/codex-proxy/v$pkgver/LICENCE")
sha256sums=('7090d2e215c8e67c194fbae7688619b3d2cd731367fc17fbc18dbc31fe534d26'
            '5dc80d0a1934cf54418c08c1c30d1139cd8c3cb830334d8f080c265d0ef0a1be')
noextract=("$_appname-$pkgver-linux-x86_64.AppImage")

package() {
    install -Dm755 "$srcdir/$_appname-$pkgver-linux-x86_64.AppImage" \
        "$pkgdir/opt/codex-proxy/codex-proxy.AppImage"
    install -dm755 "$pkgdir/usr/bin"
    ln -s /opt/codex-proxy/codex-proxy.AppImage "$pkgdir/usr/bin/codex-proxy"
    install -Dm644 "$srcdir/LICENSE-$pkgver" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
