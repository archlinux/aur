obj-m += btusb.o btmtk.o

# Linux 7.4 splits btusb into btusb_main.c and an optional Qualcomm transport. The
# Qualcomm object is built exactly when the host config enables it, which is when
# btusb_qcom.h declares real functions instead of stubs.
btusb-y := btusb_main.o
btusb-$(CONFIG_BT_HCIBTUSB_QCOM) += btusb_qcom.o

# Linux 7.4 also moved h4_recv_skb() into the core Bluetooth module. A host with
# include/net/bluetooth/hci_h4.h already exports it. Any other host gets the
# package's copy built into btusb, with the matching header found first.
ifeq ($(wildcard $(srctree)/include/net/bluetooth/hci_h4.h),)
btusb-y += hci_h4.o
ccflags-y += -I$(src)/compat/include
endif

# Optional local package identity, generated during source preparation.
ifneq ($(wildcard $(src)/bt-local-version.h),)
ccflags-y += -include $(src)/bt-local-version.h
endif
