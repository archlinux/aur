# Maintainer: Nocifer <apmichalopoulos at gmail dot com>
# Contributor: Mesmer <mesmer@fisica.if.uff.br>
# Contributor: Troy Will <troydwill at gmail dot com>
# Contributor: /dev/rs0                  </dev/rs0@secretco.de.com>
# Contributor: Jacek Burghardt           <jacek@hebe.us>
# Contributor: Vojtech Aschenbrenner     <v@asch.cz>
# Contributor: Jason Gardner             <buhrietoe@gmail.com>
# Contributor: Ross melin                <rdmelin@gmail.com>
# Contributor: (Parabola): Márcio Silva   <coadde@lavabit.com>
# Contributor: (Parabola): André Silva    <emulatorman@lavabit.com>
# Contributor: Charles Spence IV         <cspence@unomaha.edu>
# Contributor: Joe Julian                <me@joejulian.name>
# Originally based on a Debian Squeeze package

pkgname=zoneminder
pkgver=1.38.7
pkgrel=1
pkgdesc='A full-featured, open source, state-of-the-art video surveillance software system'
arch=('any')
url='https://zoneminder.com/'
license=('GPL-2.0-only AND MIT')
depends=('arp-scan' 'ffmpeg' 'gsoap' 'libvncserver' 'mosquitto' 'php-apcu' 'php-fpm' 'php-gd' 'nlohmann-json' 'polkit'
         'perl-archive-zip' 'perl-crypt-eksblowfish' 'perl-cryptx' 'perl-data-dump' 'perl-data-uuid' 'perl-date-manip' 'perl-datetime' 'perl-dbd-mysql' 'perl-device-serialport'
         'perl-file-slurp' 'perl-html-formatter' 'perl-image-info' 'perl-io-socket-multicast' 'perl-io-socket-ssl' 'perl-json-maybexs' 'perl-libwww' 'perl-lwp-protocol-https'
         'perl-mime-lite' 'perl-mime-tools' 'perl-net-sftp-foreign' 'perl-number-bytes-human' 'perl-php-serialization' 'perl-soap-lite' 'perl-soap-wsdl' 'perl-sys-cpu' 'perl-sys-meminfo'
         'perl-sys-mmap' 'perl-uri-encode' 'perl-x10' 'perl-xml-libxml')
makedepends=('cmake')
optdepends=('mariadb'
            'apache'
            'nginx'
            'fcgiwrap: required if using nginx'
            'spawn-fcgi: required if using nginx'
            'multiwatch: required if using nginx'
            'zmeventnotification: machine learning-powered recognition engine & event notification server'
            'wget: for probing some camera models'
            'libunwind: better debug logs')
backup=("etc/php/conf.d/${pkgname}.ini")
install=${pkgname}.install
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/ZoneMinder/${pkgname}/archive/refs/tags/${pkgver}.tar.gz"
        'crud-3.2.0.tar.gz::https://github.com/FriendsOfCake/crud/archive/v3.2.0.tar.gz'
        'CakePHP-Enum-Behavior-1.0-zm.tar.gz::https://github.com/ZoneMinder/CakePHP-Enum-Behavior/archive/1.0-zm.tar.gz'
        'RtspServer-7ad670b230725ecf74b16d9a043b3420d2c96af9.tar.gz::https://github.com/ZoneMinder/RtspServer/archive/7ad670b230725ecf74b16d9a043b3420d2c96af9.tar.gz'
        'CxxUrl-eaf46c0207df24853a238d4499e7f4426d9d234c.tar.gz::https://github.com/chmike/CxxUrl/archive/eaf46c0207df24853a238d4499e7f4426d9d234c.tar.gz'
        "${pkgname}-nginx.conf"
        "${pkgname}-httpd.conf"
        "${pkgname}-php.ini"
        "fcgiwrap-multiwatch.service")
b2sums=('0b91e8a098cfa6b2d74c87b4c3d9efa59c7307fcb825abd4e4471bebbe0dce009d76461875cd23bd34bd6ff667b45bb92f350d2ff8a75fd9d648562ee985c512'
        'a6d2c6960515f5b3402c306eb28710d00abce19d07a38a76a841928b69573cb30608f50e7ad458dd8771bb9267e56df68c1037019abb7b5eec4d990a33f9c234'
        '7d5b18e1a7a21c967128745591870cd5bf5b380c55a62f7c465f7cf1fd718961fb392b5bc80c941bf9a9819e7c87829ca6217d19505c655ffdc859e50662659c'
        'd0511b628c5fc1f7463db873b238c5fe84fd501eef6b0502040d1b18ca31a9e4c760ab23f635af05e451cf705c296ad148111b76498071493117dd192f9d8325'
        'fedbb69dd0ed76b07ee8c62de116067dad392614423b5f83c5395ee5de609fedbee2eb4cca0f31dab1c5f4551a4c2ff0e3ac356c7f93f292aad8332e1ab1a0fe'
        '3886117b5471ab62a291a6d068f2bc168c1467da512a68b049a02046ab15ced1078cd96e342222ff8393858ce206ed03fe102b09db4534b97bd3b95d76c3e8cd'
        '9ce42fe44f2c3c1a1b205d36e08e0703519d3bf955c14538171f4b9eabfeae8847fda37b53bfded8e371e6765ef9ecc6a59d3a719ddc1b0acf4f486a925ed6ba'
        'd29126e6bb733a9655573e5e2f1934d248f47d301361dbf4a4b1db67bea1c244d3a902f3d4d3aecca7de64c39eeca88803bde72740bc805163c790a6dbd13a54'
        '80354a9fc9de49f87183f2a0d7141b227bdd1eac421cfd5760e08d81e8e93a3c8ef6d9ec64c1c73cf0816a882da12527f9f0e2fce917991f1244900e3d973aef')

prepare () {
    cd ${pkgname}-${pkgver}

    # Fix the launcher
    sed -i 's|localhost/zm|localhost:8095|g' misc/${pkgname}.desktop.in

    # Tweak the systemd service file
    sed -i 's|After=network.target mysqld.service httpd.service|After=network.target mysqld.service httpd.service nginx.service|g' misc/${pkgname}.service.in
    sed -i 's|Requires=mysqld.service httpd.service|Wants=mysqld.service httpd.service nginx.service|g' misc/${pkgname}.service.in

    # Move third-party plugins into place
    mv ../crud-3.2.0/* web/api/app/Plugin/Crud
    mv ../CakePHP-Enum-Behavior-1.0-zm/* web/api/app/Plugin/CakePHP-Enum-Behavior
    mv ../RtspServer-7ad670b230725ecf74b16d9a043b3420d2c96af9/* dep/RtspServer
    mv ../CxxUrl-eaf46c0207df24853a238d4499e7f4426d9d234c/* dep/CxxUrl
}

build() {
    cd ${pkgname}-${pkgver}

    cmake -DCMAKE_INSTALL_PREFIX=/usr \
          -DENABLE_INSTALL=OFF \
          -DZM_CONFIG_DIR=/etc/${pkgname} \
          -DZM_CONFIG_SUBDIR=/etc/${pkgname}/conf.d \
          -DZM_RUNDIR=/run/${pkgname} \
          -DZM_SOCKDIR=/run/${pkgname} \
          -DZM_LOGDIR=/var/log/${pkgname} \
          -DZM_TMPDIR=/var/tmp/${pkgname} \
          -DZM_CONTENTDIR=/var/lib/${pkgname} \
          -DZM_CACHEDIR=/var/lib/${pkgname}/cache \
          -DZM_WEBDIR=/usr/share/webapps/${pkgname}/www \
          -DZM_CGIDIR=/usr/share/webapps/${pkgname}/cgi-bin \
          -DZM_WEB_USER=http \
          -Wno-dev .

    cmake --build .
}

package() {
    cd ${pkgname}-${pkgver}

    make DESTDIR="${pkgdir}" install

    # Remove static cruft
    rm -r "${pkgdir}"/usr/cmake
    rm -r "${pkgdir}"/usr/include

    # Create ZM_LOGDIR
    install -dm755 -o http -g http                              "${pkgdir}"/var/log/${pkgname}

    # Create ZM_CONTENTDIR and its subfolders
    install -dm775 -o http -g http                              "${pkgdir}"/var/lib/${pkgname}/{cache,events,images}

    # Link ZM_CGIDIR and ZM_CACHEDIR inside ZM_WEBDIR and set correct permissions
    ln -sf /usr/share/webapps/${pkgname}/cgi-bin                "${pkgdir}"/usr/share/webapps/${pkgname}/www
    ln -sf /var/lib/${pkgname}/cache                            "${pkgdir}"/usr/share/webapps/${pkgname}/www
    chown -Rh http:http                                         "${pkgdir}"/usr/share/webapps/${pkgname}

    # Link ZM_WEBDIR/api/app/tmp to ZM_TMPDIR
    ln -sf /var/tmp/${pkgname}                                  "${pkgdir}"/usr/share/webapps/${pkgname}/www/api/app/tmp

    # Fix for hardcoded /zm/ links (credit goes to @Kubax on AUR)
    ln -sf /usr/share/webapps/${pkgname}/www                    "${pkgdir}"/usr/share/webapps/${pkgname}/www/zm

    # Set correct permissions for ZM_CONFIG_DIR & ZM_CONFIG_SUBDIR
    chmod -R 755                                                "${pkgdir}"/etc/${pkgname}
    chmod 644                                                   "${pkgdir}"/etc/${pkgname}/zm.conf
    chmod 644                                                   "${pkgdir}"/etc/${pkgname}/conf.d/*

    # Nginx
    install -Dm644 "${srcdir}"/${pkgname}-nginx.conf            "${pkgdir}"/usr/share/${pkgname}/conf/nginx.conf

    # Apache
    install -Dm644 "${srcdir}"/${pkgname}-httpd.conf            "${pkgdir}"/usr/share/${pkgname}/conf/httpd.conf

    # php.ini extension
    install -Dm644 "${srcdir}"/${pkgname}-php.ini               "${pkgdir}"/etc/php/conf.d/${pkgname}.ini

    # fcgiwrap-multiwatch service
    install -Dm644 "${srcdir}"/fcgiwrap-multiwatch.service      "${pkgdir}"/usr/lib/systemd/system/fcgiwrap-multiwatch.service

    # systemd service
    install -Dm644 misc/${pkgname}.service                      "${pkgdir}"/usr/lib/systemd/system/${pkgname}.service

    # systemd tmpfile
    install -Dm644 misc/${pkgname}-tmpfiles.conf                "${pkgdir}"/usr/lib/tmpfiles.d/${pkgname}.conf

    # logrotate conf file
    install -Dm644 misc/logrotate.conf                          "${pkgdir}"/etc/logrotate.d/${pkgname}

    # database schemas
    install -Dm644 db/zm*.sql                                   "${pkgdir}"/usr/share/${pkgname}/db

    # licenses
    install -Dm644 web/api/app/Plugin/Crud/LICENSE.txt          "${pkgdir}"/usr/share/licenses/${pkgname}/Crud
    install -Dm644 dep/RtspServer/LICENSE                       "${pkgdir}"/usr/share/licenses/${pkgname}/RtspServer
    install -Dm644 dep/CxxUrl/LICENSE                           "${pkgdir}"/usr/share/licenses/${pkgname}/CxxUrl
}
