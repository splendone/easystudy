from setuptools import setup, find_packages

setup(
    name="teaching-assistant-system",
    version="0.1.0",
    description="A comprehensive system to assist with educational activities",
    long_description=open("teaching_assistant_system/README.md").read(),
    long_description_content_type="text/markdown",
    author="Teaching Assistant System",
    author_email="info@example.com",
    url="https://github.com/your-organization/teaching-assistant-system",
    packages=find_packages(),
    install_requires=[
        # Add any dependencies here if needed
    ],
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Education",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
    python_requires=">=3.7",
)