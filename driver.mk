# Canon's per-component configure scripts overwrite CFLAGS and use xml2-config.
# Build the same programs together using makepkg's flags and pkg-config.
programs := build/cnijbe2 build/cnijlgmon3 build/cmdtocanonij2 build/cmdtocanonij3 \
            build/rastertocanonij build/tocanonij build/tocnpwg

.PHONY: all
all: $(programs)

build/cnijbe2: cnijbe2/src/cnijbe.c
# Keep Canon's PPD code and run the two converters directly from our CUPS entry point.
build/rastertocanonij: ../rastertocanonij.c $(filter-out rastertocanonij/src/main.c,$(wildcard rastertocanonij/src/*.c))
build/rastertocanonij: CPPFLAGS += -Irastertocanonij/src
build/cnijbe2 build/rastertocanonij: CPPFLAGS += -DPROG_PATH='"/usr/bin"'
build/rastertocanonij: LDLIBS += -lcups

build/cmdtocanonij2: cmdtocanonij2/filter/*.c
build/cmdtocanonij3: cmdtocanonij3/filter/*.c
build/cmdtocanonij2 build/cmdtocanonij3: LDLIBS += -lcnbpcnclapicom2 -ldl

build/tocanonij: tocanonij/src/*.c
build/tocanonij: CPPFLAGS += -Itocanonij/include/cncl
build/tocanonij: LDLIBS += -ldl

# mkpset.c contains unused XML helpers. The raster converter only needs CUPS.
build/tocnpwg: tocnpwg/src/main.c
build/tocnpwg: LDLIBS += -lcups

# Canon's network headers typedef bool, which is a keyword in C23.
build/cnijlgmon3: lgmon3/src/*.c
build/cnijlgmon3: CFLAGS += -std=gnu17
build/cnijlgmon3: CPPFLAGS += -Ilgmon3/src/common $(shell pkg-config --cflags libusb-1.0 libxml-2.0) \
    -DBJLIB_PATH='"/usr/lib/bjlib2"' -DENABLE_NLS -DPACKAGE='"cnijlgmon3"' \
    -DPACKAGE_LOCALE_DIR='"/usr/share/locale"' -DPACKAGE_DATA_DIR='"/usr/share/cnijlgmon3"'
build/cnijlgmon3: LDLIBS += -lcnnet2 -lcnbpnet30 -ldl \
    $(shell pkg-config --libs libusb-1.0 libxml-2.0)

$(programs): | build
	$(CC) $(CPPFLAGS) $(CFLAGS) $(LDFLAGS) -L$(CANON_LIBDIR) -o $@ $^ $(LDLIBS)

build:
	mkdir -p $@
