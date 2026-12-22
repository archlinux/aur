# Maintainer: kekmacska

_basename=zed-sans
pkgname=ttf-zed-sans
pkgver=1.2.0
pkgrel=1
pkgdesc="The Zed Sans typefaces, custom built from Iosevka. Mono counterpart is ttf-zed-mono-nerd. This is a minimalist set of them. Regular, Italic, Bold, Light"
arch=('any')
url="https://github.com/zed-industries/zed-fonts"
license=('OFL-1.1')
provides=("$_basename")
source=("https://github.com/zed-industries/zed-fonts/releases/download/1.2.0/zed-sans-$pkgver.zip" "https://raw.githubusercontent.com/zed-industries/zed-fonts/refs/heads/zed-plex/LICENSE.md")
sha256sums=('eb861c35c6f1639a674793f71135b1370ffefc9bd6e69a5ff5fffa2659f150c1' '72c3d557ff41d871680652f56afd565ba6834c90eadc45a4ec15410dce1c0c80')

package() {
    cd $srcdir

    # minimal set for basic needs
    local fontfiles=(
        "zed-sans-extended" "zed-sans-extendeditalic"
        "zed-sans-extendedbold" "zed-sans-extendedbolditalic"
        "zed-sans-extendedlight" "zed-sans-extendedlightitalic"
    )

    local basepath="/usr/share/fonts/$_basename"

    local ext="ttf"

    for font in "${fontfiles[@]}"; do
        install -Dm644 "${font}.$ext" "$pkgdir$basepath/${font}.$ext"
    done

    # License
    install -Dm644 LICENSE.md "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
