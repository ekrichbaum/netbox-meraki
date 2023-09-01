from setuptools import find_packages, setup

from netbox_netcloud.version import VERSION

setup(
    name="netbox-meraki",
    version=VERSION,
    author="Eric Krichbaum",
    author_email="eric@telic.us",
    description="Netbox Plugin to show Meraki information in Netbox.",
    url="https://github.com/",
    license="GNU GENERAL PUBLIC LICENSE",
    install_requires=[],
    packages=find_packages(),
    include_package_data=True,
)
