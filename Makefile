obj-m += dell_xps_brightness.o
dell_xps_brightness-objs := dell-xps-brightness.o

KVERSION ?= $(shell uname -r)
KDIR ?= /lib/modules/$(KVERSION)/build

# Automatically use LLVM=1 if the target kernel was built with Clang
KCONFIG_FILE := $(KDIR)/.config
ifeq ($(origin LLVM), undefined)
  ifneq ($(wildcard $(KCONFIG_FILE)),)
    ifneq ($(shell grep -E '^CONFIG_CC_IS_CLANG=y' $(KCONFIG_FILE) 2>/dev/null),)
      LLVM := 1
    endif
  endif
endif

KMAKE_FLAGS :=
ifdef LLVM
  KMAKE_FLAGS += LLVM=$(LLVM)
endif

default:
	$(MAKE) -C $(KDIR) M=$(PWD) $(KMAKE_FLAGS) modules

clean:
	$(MAKE) -C $(KDIR) M=$(PWD) $(KMAKE_FLAGS) clean
