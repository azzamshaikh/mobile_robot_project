import os
from launch import LaunchDescription
from ament_index_python.packages import get_package_share_directory
from launch.actions import IncludeLaunchDescription, SetEnvironmentVariable
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import PathJoinSubstitution
from launch_ros.substitutions import FindPackageShare

def generate_launch_description():

    ros_gz_sim_pkg = get_package_share_directory('ros_gz_sim')
    sim_env_pkg_path = FindPackageShare('sim_env')
    gz_launch_path = PathJoinSubstitution([ros_gz_sim_pkg, 'launch','gz_sim.launch.py'])

    # Gazebo:
    simulation_gazebo = os.path.join(
        get_package_share_directory('sim_env'),
        'worlds',
        'world.world'
    )
    gazebo = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(gz_launch_path),
        launch_arguments={
            'gz_args': PathJoinSubstitution([sim_env_pkg_path, 'worlds', 'world.sdf']),
            'on_exit_shutdown':'True'
            }.items(),
        )
    

    return LaunchDescription([
        SetEnvironmentVariable('GZ_SIM_RESOURCE_PATH',
                               PathJoinSubstitution([sim_env_pkg_path, 'models'])
        ),

        gazebo

    ])