from setuptools import setup, find_packages

def get_description():
    try:
        with open("README.md", encoding="utf-8") as readme_file:
            long_description = readme_file.read()
        return long_description
    except:
        return None

setup(
    name="wappalyzer-python3",
    version='0.0.11',
    description="Identify the technologies used on websites. Maintained fork of the archived python-Wappalyzer by Chris Horsley (chorsley) and contributors.",
    long_description_content_type="text/markdown",
    long_description=get_description(),
    author="Chetan",
    author_email="53407137+Chetan11-dev@users.noreply.github.com",
    maintainer="Chetan",
    maintainer_email="53407137+Chetan11-dev@users.noreply.github.com",
    license="GPLv3",
    python_requires=">=3.9",
    keywords=[
        "wappalyzer", "technology", "detection", "fingerprint", "scraping", "web"
    ],
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: GNU General Public License v3 (GPLv3)",
        "Topic :: Internet :: WWW/HTTP",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
    ],
    install_requires=[
        "beautifulsoup4",
        "lxml",
        "requests",
    ],
    url="https://github.com/omkarcloud/wappalyzer-python3",
    project_urls={
        "Homepage": "https://github.com/omkarcloud/wappalyzer-python3",
        "Bug Reports": "https://github.com/omkarcloud/wappalyzer-python3/issues",
        "Source": "https://github.com/omkarcloud/wappalyzer-python3",
    },
    packages=find_packages(include=["Wappalyzer", "Wappalyzer.*"]),
    package_data={"Wappalyzer": ["data/technologies.json"]},
    include_package_data=True,
)
