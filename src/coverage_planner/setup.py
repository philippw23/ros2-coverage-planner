from glob import glob

from setuptools import find_packages, setup

package_name = 'coverage_planner'

setup(
    name=package_name,
    version='0.1.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', glob('launch/*.launch.py')),
        ('share/' + package_name + '/config', glob('config/*.yaml')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Philipp Wiese',
    maintainer_email='todo@todo.todo',
    description='Boustrophedon coverage path planner that drives a robot over a map with Nav2.',
    license='MIT',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'coverage_node = coverage_planner.coverage_node:main',
        ],
    },
)
