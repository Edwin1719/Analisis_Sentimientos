"""
Setup configuration for Análisis de Sentimientos Mejorado
"""

from setuptools import setup, find_packages

# Read README for long description
with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

# Read requirements
with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="analisis-sentimientos-mejorado",
    version="2.0.0",
    author="Edwin Quintero Alzate",
    author_email="egqa1975@gmail.com",
    description="Aplicación web moderna para análisis de sentimientos con múltiples algoritmos",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/Edwin1719/analisis-sentimientos-mejorado",
    project_urls={
        "Bug Tracker": "https://github.com/Edwin1719/analisis-sentimientos-mejorado/issues",
        "Documentation": "https://github.com/Edwin1719/analisis-sentimientos-mejorado/blob/main/README.md",
        "Source Code": "https://github.com/Edwin1719/analisis-sentimientos-mejorado",
        "LinkedIn": "https://www.linkedin.com/in/edwinquintero0329/",
    },
    packages=find_packages(),
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: Developers",
        "Intended Audience :: Science/Research",
        "Intended Audience :: Education",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "Topic :: Text Processing :: Linguistic",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Operating System :: OS Independent",
        "Framework :: Streamlit",
        "Natural Language :: Spanish",
        "Natural Language :: English",
    ],
    python_requires=">=3.8",
    install_requires=requirements,
    extras_require={
        "dev": [
            "pytest>=7.0.0",
            "pytest-cov>=4.0.0",
            "black>=22.0.0",
            "flake8>=5.0.0",
            "isort>=5.0.0",
            "mypy>=0.991",
        ],
        "gpu": [
            "torch[cuda]>=1.12.0",
        ],
        "full": [
            "pytest>=7.0.0",
            "pytest-cov>=4.0.0",
            "black>=22.0.0",
            "flake8>=5.0.0",
            "isort>=5.0.0",
            "mypy>=0.991",
            "torch[cuda]>=1.12.0",
        ]
    },
    entry_points={
        "console_scripts": [
            "sentiment-analyzer=App_Mejorado:main",
        ],
    },
    keywords=[
        "sentiment analysis",
        "natural language processing",
        "nlp",
        "streamlit",
        "machine learning",
        "text analysis",
        "vader",
        "textblob",
        "bert",
        "transformers",
        "spanish",
        "multilingual",
        "data science",
        "web app"
    ],
    include_package_data=True,
    package_data={
        "": ["*.md", "*.txt", "*.yml", "*.yaml", "*.json"],
    },
    zip_safe=False,
    platforms=["any"],
)