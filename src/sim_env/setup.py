from setuptools import find_packages, setup
import os
from glob import glob

package_name = 'sim_env'

def get_data_files():
    data_files = [
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'), glob('launch/*.launch.*')),
        (os.path.join('share', package_name, 'worlds'), glob('worlds/*')),
    ]
    # Preserve full directory structure under models/
    for dirpath, dirnames, filenames in os.walk('models'):
        if filenames:
            install_dir = os.path.join('share', package_name, dirpath)
            files = [os.path.join(dirpath, f) for f in filenames]
            data_files.append((install_dir, files))
    return data_files

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=get_data_files(),
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='azzam',
    maintainer_email='azzam@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
        ],
    },
)
