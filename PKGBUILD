# Maintainer: Missing_Love <0xwymx0@gmail.com>

pkgname=ppm-bin
pkgver=0.1.2
pkgrel=1
pkgdesc='Pumpkin Package Manager for Minecraft server plugins (prebuilt)'
arch=('x86_64' 'aarch64')
url='https://github.com/Pumpkin-MC/ppm'
license=('GPL-3.0-or-later')
depends=('glibc>=2.39' 'libgcc')
provides=("ppm=$pkgver")
conflicts=('ppm')
options=('!strip' '!debug')

# This release is built from Pumpkin-MC/ppm PR #9 and hosted by the maintainer.
_release="https://github.com/Q2297045667/ppm/releases/download/$pkgver"
source=("ppm-$pkgver-LICENSE::$_release/LICENSE")
source_x86_64=("ppm-$pkgver-x86_64::$_release/ppm-X64-Linux")
source_aarch64=("ppm-$pkgver-aarch64::$_release/ppm-ARM64-Linux")
sha256sums=('3972dc9744f6499f0f9b2dbf76696f2ae7ad8af9b23dde66d6af86c9dfb36986')
sha256sums_x86_64=('3c024942710f6b6487d30af4c3f5d374faac7cb81ee30df13898c5a72eca4fe6')
sha256sums_aarch64=('600a069c56b1320394eee56e439fd2edc1bce465aca528fe49433cb4c8ec910e')

package() {
    local ppm="$pkgdir/usr/bin/ppm" shell
    install -Dm755 "ppm-$pkgver-$CARCH" "$ppm"
    install -Dm644 "ppm-$pkgver-LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"

    export PPM_NO_SELF_INSTALL=1 PPM_LOCALE=en_US
    unset PPM_LOCALES_DIR
    for shell in bash zsh fish; do
        "$ppm" completions "$shell" > "ppm.$shell"
    done
    install -Dm644 ppm.bash "$pkgdir/usr/share/bash-completion/completions/ppm"
    install -Dm644 ppm.zsh "$pkgdir/usr/share/zsh/site-functions/_ppm"
    install -Dm644 ppm.fish "$pkgdir/usr/share/fish/vendor_completions.d/ppm.fish"
}
