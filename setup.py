from setuptools import setup, find_packages

setup(
    name="mcp_kali_connector",
    version="1.0.0",
    packages=find_packages(),
    install_requires=[
        "requests",
        "fastmcp"
    ],
    include_package_data=True,
    entry_points={
        "console_scripts": [
            "kali-mcp=mcp_kali_connector.server:run",
        ]
    },
    author="Jayakumar",
    description="A unique MCP connector package to run Kali Linux tools via AI",
)
