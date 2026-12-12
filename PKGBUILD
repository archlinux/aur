# Maintainer: Felipe BF <fprgw32 at gmail dot com>
# Contributor: MiguVT <contacto@miguvt.com>
# Contributor: dakataca <🐬danieldakataca@gmail.com>
# Contributor: Cristophero <cristophero.alvarado@gmail.com>

_name=pseint
pkgname="${_name}-bin"
pkgver=20250314
pkgrel=3
pkgdesc='Tool to learn the basics of programming using a simple and intuitive pseudolanguage in Spanish'
arch=('x86_64')
url='http://pseint.sourceforge.net'
license=('GPL-2.0-only')
provides=("${_name}")
conflicts=("${_name}")
depends=('wxwidgets-gtk3' 'glu')
makedepends=('rsync')

source=("${_name}-$pkgver.tgz::https://downloads.sourceforge.net/project/${_name}/$pkgver/${_name}-l64-$pkgver.tgz")
sha256sums=('871312634da8e1a0e45b0badbdcb8a0e67dbe51e4bf8cf5fe3ff37fd9817191b')
noextract=(creator.psz)

# Función 'prepare': Prepara el entorno antes de compilar/empaquetar el paquete.
prepare() {
    cd ${_name}
    cat > ${_name}.desktop << EOF
[Desktop Entry]
Version=$pkgver-$pkgrel
Type=Application
Name=PSeInt PSeudocode Interpreter.
Name[es]=PSeInt PSeudocódigo Intérprete.
GenericName=PSeInt
Comment=Tool to learn the basics of programming using a simple and intuitive pseudolanguage in Spanish.
Comment[es]=Herramienta para aprender las bases de la programación usando un simple e intuitivo pseudolenguaje en español.
Exec=/opt/${_name} %F
Icon=${_name}
Terminal=false
Categories=Development;Education;
EOF
}

# Función 'pkgver': Devuelve la versión del paquete.
pkgver(){
    cd ${_name}
    cat version
}

# Función 'package': Empaqueta los archivos compilados en el paquete final.
package(){
    cd ${_name}

    # Crear el directorio de destino y copiar en él, el contenido de pseint-bin.
    rsync -a . --mkpath "$pkgdir/opt/${_name}/"

    # Instala el archivo .desktop en la ubicación (-t) adecuada.
    install -Dvm644 "${_name}.desktop" -t "$pkgdir/usr/share/applications"

    # Instalar icono de pseint-bin.
    install -Dvm644 "imgs/icon.icns" "$pkgdir/usr/share/pixmaps/${_name}.icns"

    # Crea un archivo ejecutable en la ubicación /usr/bin/${_name} que ejecuta el programa wxPSeInt(pseint).
    install -Dvm755 <(echo -e '#!/usr/bin/env bash\n/opt/pseint/wxPSeInt') $pkgdir/usr/bin/${_name}
}

