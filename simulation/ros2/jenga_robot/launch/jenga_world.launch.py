import os
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription, TimerAction
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory


def generate_launch_description():
    xarm_launch = os.path.join(
        get_package_share_directory('xarm_gazebo'),
        'launch',
        'xarm6_beside_table_gazebo.launch.py',
    )
    block_sdf = os.path.join(
        get_package_share_directory('jenga_robot'),
        'models', 'jenga_block', 'model.sdf',
    )

    # Table top in xarm_gazebo demo world is at z ~= 1.015 m.
    # Block resting center on table is z ~= 1.01995 m.
    z_rest = 1.020
    h = 0.0099

    def spawn(name, x, y, z, yaw=0.0):
        return Node(
            package='gazebo_ros',
            executable='spawn_entity.py',
            arguments=[
                '-entity', name,
                '-file', block_sdf,
                '-x', str(x), '-y', str(y), '-z', str(z),
                '-Y', str(yaw),
            ],
            output='screen',
        )

    spawns = [
        # two bottom blocks touching side by side (along Y), one on top
        spawn('jenga_block_1', 0.25, -0.0085, z_rest),
        spawn('jenga_block_2', 0.25,  0.0085, z_rest),
        spawn('jenga_block_3', 0.25,  0.0,    z_rest + h + 0.001),
    ]

    return LaunchDescription([
        IncludeLaunchDescription(PythonLaunchDescriptionSource(xarm_launch)),
        TimerAction(period=10.0, actions=spawns),
    ])
