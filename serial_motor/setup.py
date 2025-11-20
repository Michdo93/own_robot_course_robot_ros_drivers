from setuptools import find_packages, setup

import os
from glob import glob

package_name = 'serial_motor'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name), glob('launch/*.launch.py'))
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='roboticsmaster',
    maintainer_email='ydhqteq2lmmc7z98pq7yh6nds4ovuf@bots.bitbucket.org',
    description='TODO: Package description',
    license='TODO: License declaration',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'serial_motor_driver = serial_motor.motor_driver:main'
        ],
    },
)
