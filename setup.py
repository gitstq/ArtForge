from setuptools import setup, find_packages

setup(
    name="artforge",
    version="1.0.0",
    description="Lightweight Terminal ASCII Art Intelligent Generation Engine",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    author="gitstq",
    url="https://github.com/gitstq/ArtForge",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    python_requires=">=3.8",
    entry_points={
        "console_scripts": [
            "artforge=artforge.cli:main",
        ],
    },
    classifiers=[
        "Development Status :: 4 - Beta",
        "Environment :: Console",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Topic :: Artistic Software",
        "Topic :: Utilities",
    ],
)
