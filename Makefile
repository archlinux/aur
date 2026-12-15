KVER ?= $(shell uname -r)
KDIR ?= /lib/modules/$(KVER)/build

all:
	$(MAKE) -C $(KDIR) M=$(CURDIR)/ath/ath11k modules

clean:
	-$(MAKE) -C $(KDIR) M=$(CURDIR)/ath/ath11k clean
