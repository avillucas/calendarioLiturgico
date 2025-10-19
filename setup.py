from setuptools import setup, find_packages
import os

# Leer el contenido del README para la descripción larga
this_directory = os.path.abspath(os.path.dirname(__file__))
with open(os.path.join(this_directory, 'README.md'), encoding='utf-8') as f:
    long_description = f.read()

setup(
    name='calendario_liturgico',
    version='0.1.0',
    description='Librería para calcular fechas del calendario litúrgico cristiano',
    long_description=long_description,
    long_description_content_type='text/markdown',
    author='Lucas Avila',
    author_email='tu_email@ejemplo.com',
    url='https://github.com/avillucas/calendarioLiturgico',
    packages=find_packages(),
    include_package_data=True,
    package_data={
        '': ['data/*.txt', 'contemplaciones.json'],
    },
    install_requires=[],
    python_requires='>=3.7',
    classifiers=[
        'Development Status :: 3 - Alpha',
        'Intended Audience :: Developers',
        'Intended Audience :: Religion',
        'License :: OSI Approved :: MIT License',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.7',
        'Programming Language :: Python :: 3.8',
        'Programming Language :: Python :: 3.9',
        'Programming Language :: Python :: 3.10',
        'Programming Language :: Python :: 3.11',
        'Topic :: Religion',
        'Topic :: Software Development :: Libraries :: Python Modules',
    ],
    keywords='liturgico, calendario, cristiano, pascua, adviento, cuaresma',
)
