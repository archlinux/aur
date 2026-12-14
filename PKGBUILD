# Maintainer: Will Handley <wh260@cam.ac.uk> (aur.archlinux.org/account/wjhandley)

_name=codex-proxy
pkgname=codex-proxy
pkgver=2.1.27
pkgrel=2
pkgdesc="Local headless proxy exposing ChatGPT Codex Responses API as OpenAI/Anthropic/Gemini-compatible endpoints"
arch=('x86_64')
url="https://github.com/icebear0828/codex-proxy"
license=('LicenseRef-codex-proxy-non-commercial')
depends=('nodejs')
makedepends=('npm' 'rust' 'node-gyp')
backup=()
source=("$_name-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
        "codex-proxy.sh"
        "codex-proxy.service")
sha256sums=('49ccc6f49ad6398841f14d74ef1ff3058d4b33897bbb711b14dd189f8401ee06'
            '9a97e0e98d889bc4820bff23c3c57d48037226c8ca577a187286a108a084b90e'
            '19a107c75d08274c0a08d0a82059f8044a5896e23984dcf33db36bfb3e4d0ac0')


build() {
    cd "$srcdir/$_name-$pkgver"
    npm ci --include=dev
    # npm blocks dependency install scripts; build better-sqlite3's native
    # binding from its bundled SQLite source, as its install script would.
    (cd node_modules/better-sqlite3 && node-gyp rebuild --release && \
     mv build/Release/better_sqlite3.node . && rm -r build && \
     install -Dm755 better_sqlite3.node build/Release/better_sqlite3.node && \
     rm better_sqlite3.node)
    (cd web && npm ci --include=dev)
    # Build native addon. makepkg's CFLAGS/LDFLAGS/RUSTFLAGS interfere
    # with how ring links its C/asm objects into the cdylib. Clear them
    # for the napi build to match a plain user-shell build.
    (cd native && npm ci --include=dev && \
     env -u CFLAGS -u CXXFLAGS -u LDFLAGS -u RUSTFLAGS -u CPPFLAGS \
         npm run build)
    npm run build
    npm prune --omit=dev
    (cd web && npm prune --omit=dev)
}

package() {
    cd "$srcdir/$_name-$pkgver"

    install -dm755 "$pkgdir/usr/lib/codex-proxy"
    cp -r dist node_modules package.json package-lock.json config "$pkgdir/usr/lib/codex-proxy/"

    install -dm755 "$pkgdir/usr/lib/codex-proxy/native"
    cp native/*.node native/index.js native/index.d.ts native/package.json \
        "$pkgdir/usr/lib/codex-proxy/native/"

    if [ -d public ]; then
        cp -r public "$pkgdir/usr/lib/codex-proxy/public"
    fi

    install -Dm755 "$srcdir/codex-proxy.sh" "$pkgdir/usr/bin/codex-proxy"
    install -Dm644 "$srcdir/codex-proxy.service" \
        "$pkgdir/usr/lib/systemd/user/codex-proxy.service"
    install -Dm644 LICENCE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
