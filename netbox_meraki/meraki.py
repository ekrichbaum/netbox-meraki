import requests
import json
from types import SimpleNamespace as Namespace
from dcim.models import Device
from dcim.models import Site

def get_merakidata(account: str, api_key: str):
    """Fetches data from meraki using name and token."""
    retval = type('meraki', (), {})()
    url = 'https://api.meraki.com/api/v1/organizations'
    headers = {
        'X-Cisco-Meraki-API-Key': api_key,
        'Content-Type': 'application/json' 
    }

    # Get account(s)
    device_account = ""
    req = requests.get(url, headers=headers)
    resp = json.loads(req.text, object_hook=lambda d: Namespace(**d))
    for acc in resp:
        if acc.name == account:
            device_account = acc.id

    url = 'https://api.meraki.com/api/v1/organizations/%s/devices/statuses' % device_account
    # Get routers from list of accounts
    req = requests.get(url, headers=headers)

    retval.error = ""
    data = json.loads(req.text, object_hook=lambda d: Namespace(**d))

    for device in data:
        #
        # copy some fields to more netboxy fields
        device.device_type = device.model
        # this will make tables, etc. more standard later
        #
        try:
            d = Device.objects.get(serial=device.serial)
            device.devicematch="Device exists"
            device.deviceurl=d.get_absolute_url()
        except Device.DoesNotExist:
            device.devicematch="No matching serial"
            device.deviceurl=""
        except Device.MultipleObjectsReturned:
            device.devicematch="Duplicate netbox serials"
            device.deviceurl=""

    retval.devices = data
    return retval
