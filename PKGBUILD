# Maintainer: Reihar <reihar[at]necronomicon[dot]fr>
# Maintainer: Dmitry Kharitonov <arch[at]nano-model[dot]com>
# Contributor: Jupotter <jupotter.g@gmail.com>
# Contributor: KillaB <xGenoBlast@gmail.com>
# Contributor: wizzomafizzo <wizzomafizzo@gmail.com>
# Contributor: Nick <nick@screamingfist.org>

pkgname=drl
replaces=(doomrl)
_pkgmajorver=0.10.13
pkgver=${_pkgmajorver}b
pkgrel=1
pkgdesc="A roguelike game based on the FPS Doom."
arch=('i686' 'x86_64')
url="http://drl.chaosforge.org/"
license=('GPL' 'CCPL:cc-by-nc-sa-4.0')
depends=('glu' 'lua' 'sdl3_image' 'sdl3_mixer' 'zlib')
makedepends=('ffmpeg')

source=(
    'cc-by-nc-sa-4.0.txt'
    'drl.sh'
    "https://github.com/chaosforgeorg/doomrl/releases/download/${pkgver//./_}/drl-linux-${_pkgmajorver//./}.tar.gz"
)

sha256sums=('bae5ccc863235f984a52c07d011e48a86c0c12f923be2dedd8624c7abdc22c6c'
            '4c4b691be85976158a6157b4f8e0af62e4ec2bffe3d94db6ddb996ef88fb03bd'
            '6e0953bc994d469ca5d6b2fb7a8636fea59e4e24114d8e56b158ad60a3c8f730')
sha512sums=('17d175621ac081cd1e5fee3ae720ba8d638588f3f0b505561308f4ab3eebefe2630049917abf6963fb3d28c35a175fffc40dfe74a5da8a6859e8fd5753e65d95'
            '433f83652a0f337e11897c3439bac95ca2239ef53e7392bd87ef7264465eb44933a91a1feecd6d4d708005df5072247c5b3ebe21a5be6ade79f10b69799d4e88'
            'df6bbfaa9bb814e10968d0422ad53476c232b27b60da4af5c8e47653fc211b8e3c670489f360538f409379bdd0925f2153e583b924dc7a41eba7256323556529')
b2sums=('22d19b6fb9b5542757297b6c5a61b32aff35ba11033d32a43fc52828ba1f17fce714772c9e1df864e7646729122b2f5eb136aa323552a0867c795cff4400b39a'
        '2a12085ba40b5c8cf043428296ed397fe06548bcecdfc4a622b29fb6e90be7cf146d7796180dd34fc12924bcc55b32bd5dccab03cc0b453e9b34405ec0abc585'
        '659e347891e0cb5e0d4a337c0a32587fba4c9a47ace808aeb5b8ed4d6bb29b65201deaca8d370ab2cab037e8828c160e48ad7d62fbef2e66e2cb58c77f94d024')

package() {
    cd "$srcdir/drl-linux-${_pkgmajorver//./}"

    # Copy program and required files
    install -d "$pkgdir/usr/share/drl"
    cp -a * "$pkgdir/usr/share/drl"

    # Copy script used to run program
    install -D -m755 "$srcdir/drl.sh" "$pkgdir/usr/bin/drl"

    # Copy the license file
    install -D -m644 "$srcdir/cc-by-nc-sa-4.0.txt" \
    "${pkgdir}/usr/share/licenses/${pkgname}/cc-by-nc-sa-4.0.txt"
}
