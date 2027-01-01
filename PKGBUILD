# Maintainer: Guru <anjanaya@gmail.com>
# Upstream (website): https://kotlin-toolchain.org
# Upstream (source):  https://github.com/JetBrains/kotlin-toolchain
#
# This package ships ONLY the official upstream bootstrap wrapper (the same
# script served by `curl -fsSL https://kotl.in/install.sh | sh`), installed as
# /usr/bin/kotlin. On first run it downloads the Kotlin Toolchain distribution
# and a Zulu JDK 25 into ~/.cache/JetBrains/Kotlin/cli, so no Java dependency
# is declared and the heavy (~340 MB) download happens at runtime, per user.
#
# Naming history:
# - Amper was renamed to Kotlin Toolchain in 0.11, and its `amper` wrapper
#   became `kotlin`:
#   https://blog.jetbrains.com/amper/2026/06/kotlin-toolchain-0-11/
# - Kotlin 2.4.20 renamed the compiler distribution's runner from `kotlin` to
#   `kotlinr` so that `kotlin` belongs to the Kotlin Toolchain:
#   https://kotlinlang.org/docs/whatsnew2420.html
#   extra/kotlin (2.4.21) still installs /usr/bin/kotlin, hence the conflict.
#   `kotlinc` (the compiler) is unaffected.

pkgname=kotlin-toolchain
pkgver=0.15.0
pkgrel=2
pkgdesc="JetBrains Kotlin Toolchain CLI (formerly Amper) -- bootstrap wrapper that downloads its own JDK and toolchain distribution on first run"
arch=('any')
url="https://kotlin-toolchain.org"
license=('Apache-2.0')
depends=('curl')
conflicts=('kotlin')
source=("kotlin::https://packages.jetbrains.team/maven/p/amper/amper/org/jetbrains/kotlin/kotlin-cli/${pkgver}/kotlin-cli-${pkgver}-wrapper"
        "LICENSE.txt::https://raw.githubusercontent.com/JetBrains/kotlin-toolchain/v${pkgver}/LICENSE.txt"
        "NOTICE.txt::https://raw.githubusercontent.com/JetBrains/kotlin-toolchain/v${pkgver}/NOTICE.txt")
noextract=('kotlin')
sha256sums=('b99647a39578d20ba932cc53d19523ee0a398bb9333f0faa4906c00fb58ef136'
            'f9a85c61ba4fe8bacc300053b3384b5fc7d9f585a08dc7b9a465b7c0716c4f50'
            'c88ce978e9c66bd27e0b301a4950b5cb62919de395420c229077879420adbcf4')

package() {
    install -Dm755 "${srcdir}/kotlin" "${pkgdir}/usr/bin/kotlin"
    install -Dm644 "${srcdir}/LICENSE.txt" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.txt"
    install -Dm644 "${srcdir}/NOTICE.txt" "${pkgdir}/usr/share/licenses/${pkgname}/NOTICE.txt"
}
