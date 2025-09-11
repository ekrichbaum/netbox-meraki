import re

from netbox.plugins import PluginTemplateExtension  # pylint: disable=import-error
from . import meraki

class MerakiStatus(PluginTemplateExtension):
    def __init__(self, context):
        super().__init__(context)
        self.settings = self.context["settings"].PLUGINS_CONFIG["netbox_meraki"]
        self.tenant = self.context["object"].name or ""  # name can be None.
        self.meraki_account = self.context["object"].cf["meraki_org"]
        self.meraki_api_key = self.settings["meraki_api_key"]
    def left_page(self):
        """Adds a status table to the page."""
        extra_context = {
        }
        if not((self.meraki_api_key in (None, '')) or (self.meraki_account in (None, ''))):
            try:
                extra_context["meraki"] = meraki.get_merakidata(
                    self.meraki_account,
                    self.meraki_api_key,
                )
            except Exception as err:  # pylint: disable=broad-except
                # Be very defensive so that broken Prometheus doesn't break Netbox.
                extra_context["err"]=err
                pass
        return self.render("tenant_meraki_box.html", extra_context=extra_context)

class MerakiStatusTenant(MerakiStatus):
    model = ("tenancy.tenant", )

template_extensions = [  # pylint: disable=invalid-name
    MerakiStatusTenant,
]
