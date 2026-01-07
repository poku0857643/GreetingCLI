from setuptools import setup, find_packages

setup(
    name="greeting_cli",
    version="0.1.0",
    description="Production-ready greeting CLI.",
    author="Lucy",
    py_modules=["greeting_cli"],
    install_requires=[],
    packages=find_packages(),
    entry_points={
        'console_scripts': [
            'greeting=greeting_cli:main',
        ],
    },
    classifiers=[
"Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
    python_requires=">=3.8",
)
