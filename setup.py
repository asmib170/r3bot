from setuptools import find_packages, setup
import os 
from glob import glob

package_name = 'r3bot'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),

        ('share/' + package_name, ['package.xml']),

        (os.path.join('share', package_name, 'description'),
            glob('description/*.urdf')),

        (os.path.join('share', package_name, 'launch'),
            glob('launch/*.launch.yaml')),

        (os.path.join('share', package_name, 'config', 'rviz'),
            glob('config/rviz/*.rviz')),

        (os.path.join('share', package_name, 'config', 'controllers'),
            glob('config/controllers/*.yaml')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='asmi-battoo',
    maintainer_email='asmi.battoo@gmail.com',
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
