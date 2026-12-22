# Maintainer: LightDot <lightdot -a-t- server.si>

pkgname=alpine
pkgver=2.26
pkgrel=4
arch=('x86_64' 'i686' 'armv6h' 'armv6l' 'armv7h' 'armv7l' 'aarch64')
pkgdesc="A free software email and usenet client, a rewrite of Pine which was a continuation of the venerable ELM."
url="https://alpineapp.email/"
license=('APACHE-2.0')
depends=(
	'gettext'
	'krb5'
	'libldap'
	'pam'
)
optdepends=(
	'aspell: for spell-checking support'
	'hunspell: for spell-checking support'
	'topal: glue program that links GnuPG and alpine'
)
provides=('pico' 'pine' 're-alpine')
conflicts=('pico' 'pine' 're-alpine' 'alpine-fancythreading')
replaces=('pico' 'pine' 're-alpine' 'alpine-fancythreading')
options=('!makeflags')
source=(
	"https://alpineapp.email/alpine/release/src/alpine-${pkgver}.tar.xz"
	"maildir-${pkgver}.patch.gz::https://alpineapp.email/alpine/patches/alpine-${pkgver}/maildir.patch.gz"
	"fancy-${pkgver}.patch.gz::https://alpineapp.email/alpine/patches/alpine-${pkgver}/fancy.patch.gz"
	"fillpara-${pkgver}.patch.gz::https://alpineapp.email/alpine/patches/alpine-${pkgver}/fillpara.patch.gz"
	"compose-${pkgver}.patch.gz::https://alpineapp.email/alpine/patches/alpine-${pkgver}/compose.patch.gz"
	"longurl-${pkgver}.patch.gz::https://alpineapp.email/alpine/patches/alpine-${pkgver}/longurl.patch.gz"
	"alpine-c-client-openssl.patch"
	"alpine-smime-openssl.patch")
sha256sums=(
	'c0779c2be6c47d30554854a3e14ef5e36539502b331068851329275898a9baba'
	'57808418b02a0e1cb826940068aa10eaed827b2b23609f05fd2015ec92043d37'
	'c178459dd885e4caa32640e5ce63c689ec4752a1e039ddb149e034b935fe5181'
	'960bb9656353529964e86f0f782bf032f9aae36af9493ed7f2c8ccfd5695330f'
	'013d31d95dbf6e31c1ebfdcb745481cf31fd0df466b81e077a7538dcfe75a9f4'
	'b29b4b6f8986c4c07ce2db21b6ff27341b4f7c0844c3dee8c1c63b0536fc88b2'
	'8c309522b28bb986fefa4781dd612c3aaf022c64862111dc796d05c0ea4b5384'
	'70f024ad613ccf3d41814a8fb3c46cd63fa99a74df80cce982a0a2cb317313db')


build() {
	cd "${pkgname}-${pkgver}"

	# Temporary OpenSSL 4 patches
	patch -p1 -i "${srcdir}/alpine-c-client-openssl.patch"
	patch -p1 -i "${srcdir}/alpine-smime-openssl.patch"

	# Apply select upstream patches
	# https://alpineapp.email/alpine/
	# Maildir patch
	patch -p1 -i "${srcdir}/fancy-${pkgver}.patch"
	# Fancy Thread Interface
	patch -p1 -i "${srcdir}/maildir-${pkgver}.patch"
	# Justify paragraphs that contain more than one level of quoting
	patch -p1 -i "${srcdir}/fillpara-${pkgver}.patch"
	# Add new subcommands to the compose command
	patch -p1 -i "${srcdir}/compose-${pkgver}.patch"
	# Recognize multiline URLs
	patch -p1 -i "${srcdir}/longurl-${pkgver}.patch"

	CFLAGS="-Wno-error=incompatible-pointer-types -std=gnu17" \
	LIBS+="-lpam -lkrb5 -lcrypto" ./configure --prefix=/usr \
	--without-tcl \
	--disable-shared \
	--with-passfile=.alpine.passfile \
	--with-system-pinerc=/etc/${pkgname}.d/pine.conf \
	--with-system-fixed-pinerc=/etc/${pkgname}.d/pine.conf.fixed

	make
}

package() {
	cd "${pkgname}-${pkgver}"

	make DESTDIR="${pkgdir}" install
	install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
	install -Dm644 NOTICE "${pkgdir}/usr/share/doc/${pkgname}/NOTICE"
	install -m644 README "${pkgdir}/usr/share/doc/${pkgname}/README"
	install -m644 README.maildir "${pkgdir}/usr/share/doc/${pkgname}/README.maildir"
}
