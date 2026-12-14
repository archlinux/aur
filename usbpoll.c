// SPDX-License-Identifier: GPL-2.0
/*
 * Override the interrupt endpoint polling interval of selected low/full-speed
 * USB devices.
 *
 * usbhid.mousepoll and friends set urb->interval, which xHCI ignores: it polls
 * at the interval derived from the endpoint descriptor's bInterval when the
 * configuration is installed. This module rewrites bInterval in the cached
 * descriptors and re-installs the active configuration.
 */
#include <linux/module.h>
#include <linux/usb.h>
#include <linux/slab.h>
#include <linux/mutex.h>
#include <linux/list.h>

#define MAX_DEVICES 16
#define MAX_PATCHED_EPS 32

struct target {
	u16 vid, pid;
	u8 interval;
};

struct patched {
	struct list_head node;
	struct usb_device *udev;
	int n;
	u8 *field[MAX_PATCHED_EPS];
	u8 orig[MAX_PATCHED_EPS];
};

static char devices[256];
module_param_string(devices, devices, sizeof(devices), 0444);
MODULE_PARM_DESC(devices, "Comma-separated vid:pid[:interval_ms], e.g. 047d:1022,046d:c077:2");

static unsigned int interval = 1;
module_param(interval, uint, 0444);
MODULE_PARM_DESC(interval, "Default polling interval in ms (1-255)");

static struct target targets[MAX_DEVICES];
static int ntargets;
static LIST_HEAD(patched_list);
static DEFINE_MUTEX(patched_lock);

static int parse_devices(void)
{
	char *buf, *cur, *tok;
	int ret = 0;

	buf = kstrdup(devices, GFP_KERNEL);
	if (!buf)
		return -ENOMEM;

	cur = strim(buf);
	while ((tok = strsep(&cur, ",")) != NULL) {
		unsigned int vid, pid, ms = interval;
		int n;

		tok = strim(tok);
		if (!*tok)
			continue;
		n = sscanf(tok, "%x:%x:%u", &vid, &pid, &ms);
		if (n < 2 || vid > 0xffff || pid > 0xffff || ms < 1 || ms > 255) {
			pr_err("usbpoll: invalid devices entry '%s'\n", tok);
			ret = -EINVAL;
			break;
		}
		if (ntargets == MAX_DEVICES) {
			pr_err("usbpoll: more than %d devices\n", MAX_DEVICES);
			ret = -EINVAL;
			break;
		}
		targets[ntargets++] = (struct target){ vid, pid, ms };
	}

	kfree(buf);
	return ret;
}

static const struct target *find_target(struct usb_device *udev)
{
	u16 vid = le16_to_cpu(udev->descriptor.idVendor);
	u16 pid = le16_to_cpu(udev->descriptor.idProduct);
	int i;

	for (i = 0; i < ntargets; i++)
		if (targets[i].vid == vid && targets[i].pid == pid)
			return &targets[i];
	return NULL;
}

static struct patched *find_patched(struct usb_device *udev)
{
	struct patched *p;

	list_for_each_entry(p, &patched_list, node)
		if (p->udev == udev)
			return p;
	return NULL;
}

static void reconfigure(struct usb_device *udev)
{
	struct usb_host_config *cfg = READ_ONCE(udev->actconfig);

	if (cfg && udev->state != USB_STATE_NOTATTACHED)
		usb_driver_set_configuration(udev, cfg->desc.bConfigurationValue);
}

static void patch_device(struct usb_device *udev)
{
	const struct target *t = find_target(udev);
	struct patched *p;
	int c, i, a, e;

	if (!t || !udev->config)
		return;
	if (udev->speed != USB_SPEED_LOW && udev->speed != USB_SPEED_FULL) {
		dev_info(&udev->dev, "usbpoll: not low/full speed, skipping\n");
		return;
	}

	mutex_lock(&patched_lock);
	if (find_patched(udev))
		goto out;

	p = kzalloc(sizeof(*p), GFP_KERNEL);
	if (!p)
		goto out;

	for (c = 0; c < udev->descriptor.bNumConfigurations; c++) {
		struct usb_host_config *cfg = &udev->config[c];

		for (i = 0; i < cfg->desc.bNumInterfaces; i++) {
			struct usb_interface_cache *ic = cfg->intf_cache[i];

			if (!ic)
				continue;
			for (a = 0; a < ic->num_altsetting; a++) {
				struct usb_host_interface *alt = &ic->altsetting[a];

				for (e = 0; e < alt->desc.bNumEndpoints; e++) {
					struct usb_endpoint_descriptor *d = &alt->endpoint[e].desc;

					if (!usb_endpoint_xfer_int(d) || d->bInterval <= t->interval)
						continue;
					if (p->n == MAX_PATCHED_EPS)
						break;
					dev_info(&udev->dev, "usbpoll: ep %#x bInterval %u -> %u\n",
						 d->bEndpointAddress, d->bInterval, t->interval);
					p->field[p->n] = &d->bInterval;
					p->orig[p->n++] = d->bInterval;
					d->bInterval = t->interval;
				}
			}
		}
	}

	if (!p->n) {
		kfree(p);
		goto out;
	}
	p->udev = usb_get_dev(udev);
	list_add(&p->node, &patched_list);
	reconfigure(udev);
out:
	mutex_unlock(&patched_lock);
}

static void forget_device(struct usb_device *udev)
{
	struct patched *p;

	mutex_lock(&patched_lock);
	p = find_patched(udev);
	if (p) {
		list_del(&p->node);
		usb_put_dev(p->udev);
		kfree(p);
	}
	mutex_unlock(&patched_lock);
}

static int usbpoll_notify(struct notifier_block *nb, unsigned long action, void *data)
{
	struct usb_device *udev = data;

	if (action == USB_DEVICE_ADD)
		patch_device(udev);
	else if (action == USB_DEVICE_REMOVE)
		forget_device(udev);
	return NOTIFY_OK;
}

static struct notifier_block usbpoll_nb = {
	.notifier_call = usbpoll_notify,
};

static int patch_existing(struct usb_device *udev, void *unused)
{
	patch_device(udev);
	return 0;
}

static int __init usbpoll_init(void)
{
	int ret;

	if (interval < 1 || interval > 255)
		return -EINVAL;
	ret = parse_devices();
	if (ret)
		return ret;

	usb_register_notify(&usbpoll_nb);
	usb_for_each_dev(NULL, patch_existing);
	return 0;
}

static void __exit usbpoll_exit(void)
{
	struct patched *p, *tmp;
	int i;

	usb_unregister_notify(&usbpoll_nb);

	mutex_lock(&patched_lock);
	list_for_each_entry_safe(p, tmp, &patched_list, node) {
		for (i = 0; i < p->n; i++)
			*p->field[i] = p->orig[i];
		dev_info(&p->udev->dev, "usbpoll: restored original bInterval\n");
		reconfigure(p->udev);
		list_del(&p->node);
		usb_put_dev(p->udev);
		kfree(p);
	}
	mutex_unlock(&patched_lock);
}

module_init(usbpoll_init);
module_exit(usbpoll_exit);
MODULE_DESCRIPTION("Override the polling interval of selected USB devices on xHCI");
MODULE_LICENSE("GPL");
