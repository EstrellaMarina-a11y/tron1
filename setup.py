from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="tron1",
    version="0.1.0",
    author="EstrellaMarina-a11y",
    description="An intelligent AI assistant system similar to Jarvis and Hermes",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/EstrellaMarina-a11y/tron1",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
    ],
    python_requires=">=3.9",
    install_requires=[
        "nltk>=3.8.1",
        "spacy>=3.7.2",
        "transformers>=4.35.0",
        "PyQt5>=5.15.9",
        "SpeechRecognition>=3.10.0",
        "pyttsx3>=2.90",
        "requests>=2.31.0",
        "pyyaml>=6.0",
        "python-dotenv>=1.0.0",
        "psutil>=5.9.6",
    ],
)
