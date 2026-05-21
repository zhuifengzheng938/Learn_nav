import os
                                                                            
from ament_index_python.packages import get_package_share_directory           
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription                           
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node


def generate_launch_description():
    package_name = 'my_robot_description'
    package_path = get_package_share_directory(package_name)

    slam_params_file = os.path.join(package_path, 'config',                   
    'slam_toolbox.yaml')                                                          
    gazebo_launch_file = os.path.join(package_path, 'launch',                 
    'gazebo_sim.launch.py')                                                       

    gazebo_sim = IncludeLaunchDescription(                                    
            PythonLaunchDescriptionSource(gazebo_launch_file)
        )                                                                         
                    
    slam_toolbox_node = Node(
            package='slam_toolbox',
            executable='async_slam_toolbox_node',                                 
            name='slam_toolbox',                                                  
            output='screen',                                                      
            parameters=[slam_params_file],                                        
        )           
                                                                                
    return LaunchDescription([
            gazebo_sim,
            slam_toolbox_node,
        ])




