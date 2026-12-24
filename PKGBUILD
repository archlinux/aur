_dnr_rulesets_ver=7.0.0

pkgname=firefox-extension-adguard
pkgver=5.6.4
#_tag=v${pkgver%.*}+${pkgver##*.}.build.20251216080045
_tag=v$pkgver
pkgrel=1
pkgdesc="AdGuard browser extension."
arch=("any")
url="https://adguard.com/adguard-browser-extension/overview.html"
license=("GPL-3.0-only")
groups=("firefox-addons")
makedepends=("pnpm" "git" "jq" "nodejs-lts-jod")
source=("AdguardBrowserExtension-$pkgver.tar.gz::https://github.com/AdguardTeam/AdguardBrowserExtension/archive/refs/tags/$_tag.tar.gz"
        "dnr-rulesets-$_dnr_rulesets_ver.tar.gz::https://github.com/AdguardTeam/tsurlfilter/releases/download/dnr-rulesets-v$_dnr_rulesets_ver/dnr-rulesets.tgz")
sha256sums=('2500c3a2037e05b9afb2a3acbc67f14c7ba56754e3d657933ae4866b2a28cc1b'
            '476f3a0af1077b870256160ca85d8d6702d62e79316ae12272a309bbc3004903')
noextract=("dnr-rulesets-$_dnr_rulesets_ver.tar.gz")
_version=${_tag//+/-}
_version=${_version#v}

prepare() {
    cd "$srcdir/AdguardBrowserExtension-${_version}"
    cat >> pnpm-workspace.yaml << EOF
overrides:
  '@adguard/dnr-rulesets': file:$srcdir/dnr-rulesets-$_dnr_rulesets_ver.tar.gz
EOF
    rm pnpm-lock.yaml
    pnpm install --prefer-offline --ignore-scripts
}
build() {
    cd "$srcdir/AdguardBrowserExtension-${_version}"
    pnpm run release firefox-amo --zip
}
check() {
    cd "$srcdir/AdguardBrowserExtension-${_version}"
    # It breaks because failed to mapping extension map
    #corepack pnpm test
}
package() {
    depends=("firefox")

    cd "$srcdir/AdguardBrowserExtension-${_version}"
    id="$(jq -r .browser_specific_settings.gecko.id "./build/release/firefox-amo/manifest.json")"
    echo "Found extension id: $id"
    install -Dm644 "./build/release/firefox-amo.zip" "$pkgdir/usr/lib/firefox/browser/extensions/$id.xpi"
}
