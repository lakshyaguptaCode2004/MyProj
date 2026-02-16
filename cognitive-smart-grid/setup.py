"""Setup configuration for Cognitive Smart Grid"""

from setuptools import setup, find_packages

setup(
    name="cognitive-smart-grid",
    version="1.0.0",
    description="AI-Driven Adaptive Demand Response Optimization System",
    author="Smart Grid Team",
    author_email="team@smartgrid.local",
    packages=find_packages(),
    python_requires=">=3.8",
    install_requires=[
        "torch>=2.0.0",
        "tensorflow>=2.10.0",
        "scikit-learn>=1.0.0",
        "pandas>=1.3.0",
        "numpy>=1.20.0",
        "transformers>=4.0.0",
        "fastapi>=0.100.0",
        "streamlit>=1.20.0",
    ],
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Science/Research",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
)
