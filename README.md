# Meraki in NetBox

Plugin to show Meraki info in NetBox on the tenant page.

![Preview](docs/images/preview.png)

## Installation

Add the plugin to your `PLUGINS` list in `configuration.py`:

```python
PLUGINS = [
    "netbox_meraki",
]

PLUGINS_CONFIG = {
    "netbox_meraki": {
        "meraki_api_key": "92e43573d549abab5d1",
    },
}
```

Add a custom fields to Tenancy -> Tenant:
    meraki_org type text

