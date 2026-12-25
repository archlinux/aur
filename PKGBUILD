# Maintainer: Christian Hesse <mail@eworm.de>

pkgbase=omnissa-horizon-client
pkgname=(
  'omnissa-horizon-client'
  'omnissa-horizon-client-next'
  'omnissa-horizon-file-association'
  'omnissa-horizon-html5mmr'
  'omnissa-horizon-integrated-printing'
  'omnissa-horizon-scanner-client'
  'omnissa-horizon-serialport-client'
  'omnissa-horizon-usb')
pkgver=2609
_build1=8.20.0
_build2=39006907675
_long_ver="${pkgver%.*}-${_build1}-${_build2}"
_cart="CART27FQ3_LIN_${pkgver}_TARBALL"
pkgrel=3
pkgdesc='Omnissa Horizon Client - connect to Omnissa Horizon virtual desktop'
arch=('x86_64')
makedepends=('resvg' 'oxipng')
options=('!debug')
url='https://customerconnect.omnissa.com/downloads/info/slug/virtual_desktop_and_apps/omnissa_horizon_clients/8'
license=('custom')
source=("${pkgbase}-${_long_ver}.tar.gz::https://download3.omnissa.com/software/${_cart}/Omnissa-Horizon-Client-Linux-${_long_ver}.tar.gz"
        'horizon-icon.svg'
        'horizon-usb.service'
        'view-localhost.rr')
sha256sums=('c1f6c9de0c2bc5cfe213bd0acbdb27ade8d2e145e14c51b5b20f9d05039391b9'
            'ef412bcc6d3e3d45e161861a8fb2abebc1403e7e2d84c52a16552d9091efd5b0'
            '2e9ecddd7cd4d5f65c794065898d3b6ac8e6dd97d05114f7f3775da82263c6d2'
            'b7b1153892e512ff6c0436b11d8a79c96f5f4ce86d788432f82ec510483c8a27')

prepare() {
	cd "${srcdir}/Omnissa-Horizon-Client-Linux-${_long_ver}/x64/"

	for TARBALL in *.tar.gz; do
		tar xf "${TARBALL}"
	done
}

build() {
	cd "${srcdir}/Omnissa-Horizon-Client-Linux-${_long_ver}/x64/"

	# remove duplicate libraries...
	rm --force \
		"Omnissa-Horizon-PCoIP-${_long_ver}.x64/usr/lib/omnissa/"lib*.so.*.*.*
	# let's use system libstdc++...
	rm --recursive --force \
		"Omnissa-Horizon-PCoIP-${_long_ver}.x64/usr/lib/omnissa/gcc/"
	# ... and even more system libraries.
	rm --force \
		"Omnissa-Horizon-PCoIP-${_long_ver}.x64/usr/lib/omnissa/lib"{'charset.so.1','ffi.so','fuse.so.2','iconv.so.2','sigc-2.0.so'{,'.0'},'xml2.so.16','z.so.1'}
	#    /\    Warning: Removing these libraries causes causes segmentation faults...mm-libraries (lib*mm.so.*)
	#   /\7\     * C++ binding (lib*mm.so.*)
	#  /_()_\    * curl (libcurl.so.*)
	#            * openssl (libssl.so.* & libcrypto.so.*)

	# move common files into the client package...
	mv "Omnissa-Horizon-scannerClient-${_long_ver}.x64/usr/lib/omnissa/horizon/scannerSerialPortCommon/" \
		"Omnissa-Horizon-Client-${_long_ver}.x64/usr/lib/omnissa/horizon/"
	mv "Omnissa-Horizon-scannerClient-${_long_ver}.x64/usr/lib/omnissa/rdpvcbridge/" \
		"Omnissa-Horizon-Client-${_long_ver}.x64/usr/lib/omnissa/"
	rm --recursive --force \
		"Omnissa-Horizon-serialportClient-${_long_ver}.x64/usr/lib/omnissa/"{'horizon/scannerSerialPortCommon/','rdpvcbridge'}

	# force X11 for all components
	sed -i \
		-e '/^export GDK_BACKEND=x11$/a export EGL_PLATFORM=x11' \
		"Omnissa-Horizon-Client-${_long_ver}.x64/usr/bin/horizon-client"{,-next}

	# add a Comment and StartupWMClass to desktop file, use proper icon
	sed -i \
		-e '/Name=Omnissa/a Comment=Connect to Omnissa Horizon View virtual machines' \
		-e '/Name=Omnissa/a StartupWMClass=Horizon-client' \
		-e '/^Icon=/c Icon=horizon-client' \
		"Omnissa-Horizon-Client-${_long_ver}.x64/usr/share/applications/horizon.client.desktop"

	# prepare high(er) quality icons
	install -d "${srcdir}/icons"
	for SIZE in 16 24 32 48 64 96 128; do
		resvg --height "${SIZE}" --width "${SIZE}" "${srcdir}/horizon-icon.svg" -c | \
			oxipng - > "${srcdir}/icons/horizon-client-${SIZE}.png"
	done

	# split off 'horizon-client-next'...
	mkdir -p 'Omnissa-Horizon-Client-Next/usr/'{'bin','lib/omnissa/horizon/bin','share/applications'}
	mv "Omnissa-Horizon-Client-${_long_ver}.x64/usr/bin/horizon-client-next" \
		'Omnissa-Horizon-Client-Next/usr/bin/'
	mv "Omnissa-Horizon-Client-${_long_ver}.x64/usr/lib/omnissa/horizon/bin/horizon-client-next-bundle/" \
		'Omnissa-Horizon-Client-Next/usr/lib/omnissa/horizon/bin/'
	sed \
		-e '/^Exec/s|horizon-client|horizon-client-next|' \
		-e '/^Name/s|$| Next|' \
		< "Omnissa-Horizon-Client-${_long_ver}.x64/usr/share/applications/horizon.client.desktop" \
		> 'Omnissa-Horizon-Client-Next/usr/share/applications/horizon.client.next.desktop'
}

package_omnissa-horizon-client() {
	conflicts=('vmware-horizon-client'
	           'vmware-horizon-mmr'
	           'vmware-horizon-pcoip'
	           'vmware-horizon-rtav'
	           'vmware-horizon-smartcard'
	           'vmware-horizon-teams-optimization'
	           'vmware-horizon-tsdr')
	replaces=('vmware-horizon-client'
	          'vmware-horizon-mmr'
	          'vmware-horizon-pcoip'
	          'vmware-horizon-rtav'
	          'vmware-horizon-smartcard'
	          'vmware-horizon-teams-optimization'
	          'vmware-horizon-tsdr')
	# using bundled libraries for:
	#  * atkmm
	#  * cairomm
	#  * curl
	#  * glibmm
	#  * gtkmm3
	#  * openssl
	#  * pangomm
	#  * x264 (which comes with a different soname)
	depends=('at-spi2-core' 'libatk-1.0.so' 'libatk-bridge-2.0.so' 'libatspi.so'
	         'binutils'
	         'cairo' 'libcairo-gobject.so'
	         'expat' 'libexpat.so'
	         'freetype2' 'libfreetype.so'
	         'fuse2' #'libfuse.so'
	         'gdk-pixbuf2' 'libgdk_pixbuf-2.0.so'
	         'glib2' 'libglib-2.0.so' 'libgio-2.0.so' 'libgobject-2.0.so' 'libgmodule-2.0.so' 'libgthread-2.0.so'
	         'glibc'
	         'gst-plugins-base-libs' #'libgstbase-1.0.so'
	         'gstreamer' #'libgstreamer-1.0.so'
	         'gtk3' 'libgdk-3.so' 'libgtk-3.so'
	         'harfbuzz' 'libharfbuzz.so'
	         'libdrm' #'libdrm.so'
	         'libgcc' 'libgcc_s.so'
	         'libiconv' #'libiconv.so' 'libcharset.so'
	         'libpng' 'libpng16.so'
	         'libsigc++' 'libsigc-2.0.so'
	         'libstdc++' 'libstdc++.so'
	         'libx11' #'libX11.so' 'ibX11-xcb.so'
	         'libxcb' #'libxcb.so' 'libxcb-dri3.so' 'libxcb-present.so'
	         'libxcursor' #'libXcursor.so'
	         'libxdamage' #'libXdamage.so'
	         'libxext' #'libXext.so'
	         'libxfixes' #'libXfixes.so'
	         'libxi' #'libXi.so'
	         'libxinerama' #'libXinerama.so'
	         'libxkbfile' #'libxkbfile.so'
	         'libxml2' 'libxml2.so'
	         'libxrandr' #'libXrandr.so'
	         'libxrender' #'libXrender.so'
	         'libxtst' #'libXtst.so'
	         'mesa' #'libgbm.so'
	         'pango' 'libpango-1.0.so' 'libpangocairo-1.0.so' 'libpangoft2-1.0.so'
	         'pixman' 'libpixman-1.so'
	         'systemd-libs' 'libudev.so'
	         'util-linux-libs' 'libuuid.so'
	         'zlib' 'libz.so')
	optdepends=('alsa-lib: audio support via alsa'
	            'freerdp: RDP remote desktop connections'
	            'libpulse: audio support via pulse sound server'
	            'omnissa-horizon-client-next: tech preview'
	            'omnissa-horizon-html5mmr: HTML5 MultiMedia Redirection'
	            'omnissa-horizon-integrated-printing: integrated printing'
	            'omnissa-horizon-scanner-client: scanner client'
	            'omnissa-horizon-serialport-client: serialport client'
	            'omnissa-horizon-usb: USB device redirection'
	            'opensc: Common Access Card (CAC)'
	            'rdesktop: RDP remote desktop connections')
	install=omnissa-horizon-client.install

	cd "${srcdir}/Omnissa-Horizon-Client-Linux-${_long_ver}/x64/"

	cp -a "Omnissa-Horizon-Client-${_long_ver}.x64/usr/" "${pkgdir}/"
	cp -a "Omnissa-Horizon-PCoIP-${_long_ver}.x64/usr/" "${pkgdir}/"

	# drop duplicate libraries
	for LIB in 'vaapi2' 'vaapi2.7' 'vdpau'; do
		rm -rf "${pkgdir}/usr/lib/omnissa/horizon/${LIB}"
		ln -s software "${pkgdir}/usr/lib/omnissa/horizon/${LIB}"
	done

	# link for optional dependency opensc
	install -d "${pkgdir}/usr/lib/omnissa/horizon/pkcs11/"
	ln -s '../../../opensc-pkcs11.so' "${pkgdir}/usr/lib/omnissa/horizon/pkcs11/libopenscpkcs11.so"

	# install high(er) quality icons
	install -D -m0644 "${srcdir}/horizon-icon.svg" \
		"${pkgdir}/usr/share/icons/hicolor/scalable/apps/horizon-client.svg"
	for SIZE in 16 24 32 48 64 96 128; do
		install -D -m0644 "${srcdir}/icons/horizon-client-${SIZE}.png" \
			"${pkgdir}/usr/share/icons/hicolor/${SIZE}x${SIZE}/apps/horizon-client.png"
	done

	# dns name view-localhost
	install -D -m0644 "${srcdir}/view-localhost.rr" \
		"${pkgdir}/usr/lib/systemd/resolve/static.d/view-localhost.rr"
}

package_omnissa-horizon-client-next() {
	pkgdesc='Omnissa Horizon Client - connect to Omnissa Horizon virtual desktop - tech preview'
	depends=('omnissa-horizon-client')

	cd "${srcdir}/Omnissa-Horizon-Client-Linux-${_long_ver}/x64/"

	cp -a 'Omnissa-Horizon-Client-Next/usr/' "${pkgdir}/"
}

package_omnissa-horizon-file-association() {
	pkgdesc='Omnissa Horizon Client - File Association'
	depends=('omnissa-horizon-client')

	cd "${srcdir}/Omnissa-Horizon-Client-Linux-${_long_ver}/x64/"

	cp -a "Omnissa-Horizon-fileAssociation-${_long_ver}.x64/usr/" "${pkgdir}/"
}

package_omnissa-horizon-html5mmr() {
	pkgdesc='Omnissa Horizon Client - HTML5 MultiMedia Redirection'
	depends=('omnissa-horizon-client')
	conflicts=('vmware-horizon-html5mmr')
	replaces=('vmware-horizon-html5mmr')

	cd "${srcdir}/Omnissa-Horizon-Client-Linux-${_long_ver}/x64/"

	cp -a "Omnissa-Horizon-html5mmr-${_long_ver}.x64/usr/" "${pkgdir}/"
}

package_omnissa-horizon-integrated-printing() {
	pkgdesc='Omnissa Horizon Client - integrated printing'
	depends=('omnissa-horizon-client' 'libcups' 'zlib')
	conflicts=('vmware-horizon-virtual-printing' 'vmware-horizon-integrated-printing')
	replaces=('vmware-horizon-virtual-printing' 'vmware-horizon-integrated-printing')

	cd "${srcdir}/Omnissa-Horizon-Client-Linux-${_long_ver}/x64/"

	cp -a "Omnissa-Horizon-integratedPrinting-${_long_ver}.x64/usr/" "${pkgdir}/"
}

package_omnissa-horizon-scanner-client() {
	pkgdesc='Omnissa Horizon Client - scanner client'
	depends=('omnissa-horizon-client')

	cd "${srcdir}/Omnissa-Horizon-Client-Linux-${_long_ver}/x64/"

	cp -a "Omnissa-Horizon-scannerClient-${_long_ver}.x64/usr/" "${pkgdir}/"
}

package_omnissa-horizon-serialport-client() {
	pkgdesc='Omnissa Horizon Client - serialport client'
	depends=('omnissa-horizon-client' 'libutil-linux' 'zlib' 'glib2')

	cd "${srcdir}/Omnissa-Horizon-Client-Linux-${_long_ver}/x64/"

	cp -a "Omnissa-Horizon-serialportClient-${_long_ver}.x64/usr/" "${pkgdir}/"
}

package_omnissa-horizon-usb() {
	pkgdesc='Omnissa Horizon Client - USB device redirection'
	depends=('omnissa-horizon-client' 'glib2')
	conflicts=('vmware-horizon-usb')
	replaces=('vmware-horizon-usb')
	install=omnissa-horizon-usb.install

	cd "${srcdir}/Omnissa-Horizon-Client-Linux-${_long_ver}/x64/"

	cp -a "Omnissa-Horizon-USB-${_long_ver}.x64/usr/" "${pkgdir}/"

	install -D -m0644 "${srcdir}/horizon-usb.service" "${pkgdir}/usr/lib/systemd/system/horizon-usb.service"
}
