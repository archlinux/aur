# Maintainer: maintuner <zackmelan>
pkgname=openvpn-xor
pkgver=2.7.9
pkgrel=1
pkgdesc='OpenVPN with XOR patch to bypass DPI monitoring in places like China (also known as OpenVPN stealth/scramble mode)'
arch=('x86_64')
url='https://github.com/openvpn/openvpn'
depends=('openssl' 'lzo' 'lz4' 'libcap-ng' 'iproute2' 'libsystemd' 'pkcs11-helper')
optdepends=('easy-rsa' 'pam' 'qopenvpn')
makedepends=('git' 'systemd' 'make' 'pkgconf' 'automake' 'autoconf' 'python-docutils')
conflicts=('openvpn' 'openvpn-dev' 'openvpn-git' 'openvpn-xor-patched' 'libressl')
provides=('openvpn=2.7.9' 'openvpn-dev')
license=('custom')
source=("https://github.com/openvpn/openvpn/archive/v${pkgver}.tar.gz"
        "https://raw.githubusercontent.com/Tunnelblick/Tunnelblick/main/third_party/sources/openvpn/openvpn-${pkgver}/patches/02-tunnelblick-openvpn_xorpatch-a.diff"
        "https://raw.githubusercontent.com/Tunnelblick/Tunnelblick/main/third_party/sources/openvpn/openvpn-${pkgver}/patches/03-tunnelblick-openvpn_xorpatch-b.diff"
        "https://raw.githubusercontent.com/Tunnelblick/Tunnelblick/main/third_party/sources/openvpn/openvpn-${pkgver}/patches/04-tunnelblick-openvpn_xorpatch-c.diff"
        "https://raw.githubusercontent.com/Tunnelblick/Tunnelblick/main/third_party/sources/openvpn/openvpn-${pkgver}/patches/05-tunnelblick-openvpn_xorpatch-d.diff"
        "https://raw.githubusercontent.com/Tunnelblick/Tunnelblick/main/third_party/sources/openvpn/openvpn-${pkgver}/patches/06-tunnelblick-openvpn_xorpatch-e.diff"
        "https://raw.githubusercontent.com/Tunnelblick/Tunnelblick/main/third_party/sources/openvpn/openvpn-${pkgver}/patches/10-route-gateway-dhcp.diff"
        "systemd.diff"
        "openvpn-xor-watermark.diff")
sha256sums=('727d574df8d2628d7363751e326f32ae5b798353f17040c1642f2a5c7f131ae2'
            '7e07a1e28e17f3f1a146400ea1603750ea7ace328a9d503a8cfdce441febea20'
            'e6296e39d5a4bd81ae6c441cc3837073e6c2e74aaa226139ac891380ffd2ff32'
            'e73f44a106a25797ff21d9c55d6b6468c3548b4c902eba89df232f8171d18244'
            '468df92c0397445558c5d1869a7d54c21de907a7cf5064db0ee39c6f94fadbab'
            'd482e9bef168e5e166494236449fed6b1b6ac2f0e7fce9ff42534cf241b80b2a'
            'ef5ba3e42496947fcbbffd5fb7e118869a355901a467f2e2b79c9a65419b6484'
            '6e1d0147076ce0221e4e22e0a10d70c17eaa3740fe21461aff931c107416564f'
            '3f69857f9b2c27c3a391a4592b6a264d4cffe4d35166f1fcdfddac632f2b7970')
prepare() {
    cd "openvpn-${pkgver}"/

    # patch systemd
    git apply "${startdir}/systemd.diff"

    # apply Tunnelblick patches to the source
    git apply "${startdir}/02-tunnelblick-openvpn_xorpatch-a.diff"
    git apply "${startdir}/03-tunnelblick-openvpn_xorpatch-b.diff"
    git apply "${startdir}/04-tunnelblick-openvpn_xorpatch-c.diff"
    git apply "${startdir}/05-tunnelblick-openvpn_xorpatch-d.diff"
    git apply "${startdir}/06-tunnelblick-openvpn_xorpatch-e.diff"
    git apply "${startdir}/10-route-gateway-dhcp.diff"

    # apply XOR watermark patch to "brand" binary with XOR signature in version header
    git apply "${startdir}/openvpn-xor-watermark.diff"
}

build() {
    cd "openvpn-${pkgver}"/

    autoreconf -vi

    # Avoid embedding this packaging repo's git revision in the binary.
    GIT=/bin/false ./configure \
        --prefix=/usr \
        --sbindir=/usr/bin \
        --enable-iproute2 \
        --enable-pkcs11 \
        --enable-plugins \
        --enable-systemd \
        --enable-x509-alt-username \
	--enable-static=yes \
	--enable-shared \
	--disable-debug \
	--disable-plugin-auth-pam \
	--disable-dependency-tracking

    make
}

check() {
	cd "openvpn-${pkgver}"/
	make check
}

package() {
    cd "openvpn-${pkgver}"/

    # Install openvpn
    make CFLAGS="-march=native" DESTDIR="${pkgdir}" install

    # Create empty configuration directories
    install -d -m0750 -g 90 "${pkgdir}"/etc/openvpn/{client,server}

    # Install examples
    install -d -m0755 "${pkgdir}"/usr/share/openvpn
    cp -r sample/sample-config-files "${pkgdir}"/usr/share/openvpn/examples

    # Install license
    install -d -m0755 "${pkgdir}"/usr/share/licenses/openvpn/
    ln -sf /usr/share/doc/openvpn/{COPYING,COPYRIGHT.GPL} "${pkgdir}"/usr/share/licenses/openvpn/

    # Install contrib
    for FILE in $(find contrib -type f); do
    	case "$(file --brief --mime-type "${FILE}")" in
    		"text/x-shellscript") install -D -m0755 "${FILE}" "${pkgdir}/usr/share/openvpn/${FILE}" ;;
    		*) install -D -m0644 "${FILE}" "${pkgdir}/usr/share/openvpn/${FILE}" ;;
    	esac
    done

    # Install systemd files (2.7+ already grants CAP_SYS_NICE for nice support)
    install -D -m0644 distro/systemd/openvpn-client@.service ${pkgdir}/usr/lib/systemd/system/openvpn-client@.service
    install -D -m0644 distro/systemd/openvpn-server@.service ${pkgdir}/usr/lib/systemd/system/openvpn-server@.service
}
