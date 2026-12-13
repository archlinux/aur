# Maintainer: Joseph Dalrymple <joseph.dalrymple@bluelogicteam.com>
# Contributor: Alexander F. Rødseth <xyproto@archlinux.org>
# Contributor: loqs
# Contributor: Jorge Araya Navarro <jorgejavieran@yahoo.com.mx>
# Contributor: Cristian Porras <porrascristian@gmail.com>
# Contributor: Matthew Bentley <matthew@mtbentley.us>
# Contributor: HurricanePootis <hurricanepootis@protonmail.com>
# Contributor: Toolybird <toolybird at tuta dot io>

pkgbase=godot-double-bin
pkgname=(godot-double-bin godot-double-mono-bin)
pkgver=4.8
pkgrel=1
pkgdesc='Advanced cross-platform 2D and 3D game engine (double-precision build)'
arch=('x86_64' )
url="https://godotengine.org/"
license=('MIT' )
depends=('brotli' 'ca-certificates' 'embree' 'freetype2' 'glslang' 'graphite' 'harfbuzz' 'harfbuzz-icu' 'icu' 'libglvnd' 'libjpeg-turbo' 'libspeechd' 'libtheora' 'libvorbis' 'libwebp' 'libwslay' 'libxcursor' 'libxi' 'libxinerama' 'libxrandr' 'mbedtls3' 'miniupnpc' 'pcre2' 'recastnavigation' 'sdl3' )
optdepends=('pipewire-alsa: for audio support' 'pulse-native-provider: for audio support' )
source=("godot-double-4.8-1-x86_64.pkg.tar.zst::https://github.com/Norpyx-Godot/godot-double/releases/download/v4.8-1/godot-double-4.8-1-x86_64.pkg.tar.zst"
        "godot-double-mono-4.8-1-x86_64.pkg.tar.zst::https://github.com/Norpyx-Godot/godot-double/releases/download/v4.8-1/godot-double-mono-4.8-1-x86_64.pkg.tar.zst")
noextract=("godot-double-4.8-1-x86_64.pkg.tar.zst" "godot-double-mono-4.8-1-x86_64.pkg.tar.zst")
sha256sums=('efed2f0288bdd41e3dc7ab72421afe54f6b42f36928975de41ec1dcd50e24d7b'
            '2d02d2b0f8b766f9f09ce20eb45df15383037573dc6b4e82157b2e30cea9d081')

package_godot-double-bin() {
	provides=("godot-double")
	conflicts=("godot-double")
	bsdtar -xf "${srcdir}/godot-double-4.8-1-x86_64.pkg.tar.zst" -C "${pkgdir}" --strip-components=0 usr
}

package_godot-double-mono-bin() {
	provides=("godot-double-mono")
	conflicts=("godot-double-mono")
	depends+=(dotnet-sdk-8.0)
	bsdtar -xf "${srcdir}/godot-double-mono-4.8-1-x86_64.pkg.tar.zst" -C "${pkgdir}" --strip-components=0 usr
}
