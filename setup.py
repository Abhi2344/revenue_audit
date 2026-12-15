from setuptools import setup, find_packages

setup(
    name="revenue_audit",
    version="0.1.0",
    description="Revenue Audit Control for Frappe",
    author="Revenue Audit Contributors",
    packages=find_packages(),
    include_package_data=True,
    zip_safe=False,
)
