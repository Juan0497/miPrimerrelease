from setuptools import setup, find_packages

setup(
    name="miPrimerrelease",                         # Nombre del paquete
    version="0.1.0",                                # Versión inicial
    packages=find_packages(),                       # Paquetes a incluir
    description="Un paquete pip simple de saludo",  # Breve descripción
    author="Juan Fernandez",                        # Tu nombre
    author_email="Juan97f@gmail.com",               # Tu correo electrónico
    url="https://github.com/Juan0497/miPrimerrelease",     # URL del proyecto
    setup_requires=['wheel']
)
