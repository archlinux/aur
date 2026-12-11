# Maintainer: meow <sosdjolfkhgsldjkfh@gmail.com>

pkgname='bspsrc-bin'
pkgver=1.4.7
pkgrel=1
pkgdesc='map decompiler for source engine maps, written in java. git branch'
arch=('x86_64')
license=('Unlicense')
url='https://github.com/ata4/bspsrc'
groups=()
depends=('java-runtime>=24')
makedepends=('maven' 'java-environment>=24' 'git')
conflicts=()
provides=('bspsrc' 'bspinfo')
options=()
install=''
source=("https://github.com/ata4/bspsrc/releases/download/v${pkgver}/bspsrc-jar-only.zip" "https://raw.githubusercontent.com/ata4/bspsrc/refs/heads/master/icons/BSPsource.png" "https://raw.githubusercontent.com/ata4/bspsrc/refs/heads/master/icons/BSPInfo.png" 'bspinfo.sh' 'bspsrc.sh' 'bspinfo.desktop' 'bspsrc.desktop')
sha256sums=('0fd938ba1dd42d989c209994ffbe1288d5efa9198d95745d96686f75ceb922f0'
            'fdb190bc36beddacf255a8e7cab7fbb61e4cf2a930d836a5ad83884a4cb0faca'
            'a7dd1442a0639392fdbbeb63d0e31c628bf65fe2b4d3c5a556c245c7a9a8a9ec'
            '6e4deb2a43053811ea9c4948af417a3954ba221561bf4c4d936a2d65bd8d745e'
            'dca209dc5fc4e864fc4bfb3d5bd5ca473110d78392fa4cc4c4940c305235b60d'
            'cf154d0eacccff31ec1adec423764cd659bdf5adb3233c18418b537d8ca4aa60'
            '08fee4250d05734038cc263e11d1168db30c7a26a76ff3195b94701e3fae7810')
_REMOVE_START_V=('grep' '-Po' '(?:(?<=\A[v])|(?<=\A(?=[^v])))[\w\.]*(?=[\-]?[\w]*\Z)')
_GET_MAVEN_PROJECT_VER=('mvn' 'help:evaluate' '-Dexpression=project.version' '-q' '-DforceStdout')

#build() {
#}

package() {
	local _SHARE_FOLDER="${pkgdir}/usr/share/bspsrc"
	install -Dm 644 "${srcdir}/bspsrc.jar" "${_SHARE_FOLDER}/bspsrc.jar"
	install -Dm 755 "${srcdir}/bspinfo.sh" "${pkgdir}/usr/bin/bspinfo"
	install -Dm 755 "${srcdir}/bspsrc.sh" "${pkgdir}/usr/bin/bspsrc"
	install -Dm 755 "${srcdir}/BSPsource.png" "${_SHARE_FOLDER}/BSPSourceIcon.png"
	install -Dm 755 "${srcdir}/BSPInfo.png" "${_SHARE_FOLDER}/BSPInfoIcon.png"
	install -Dm 755 "${srcdir}/bspsrc.desktop" "${pkgdir}/usr/share/applications/bspsrc.desktop"
	install -Dm 755 "${srcdir}/bspinfo.desktop" "${pkgdir}/usr/share/applications/bspinfo.desktop"
}
	
