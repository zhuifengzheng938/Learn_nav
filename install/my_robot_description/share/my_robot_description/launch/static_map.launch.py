import os       
                                                                                      
from ament_index_python.packages import get_package_share_directory                 
from launch import LaunchDescription                                                
from launch_ros.actions import Node     
from launch.actions import DeclareLaunchArgument                              
from launch.substitutions import LaunchConfiguration

                                                                                    
                                                                                    
def generate_launch_description():                                                  
    package_name = 'my_robot_description'
    package_path = get_package_share_directory(package_name)
    rviz_config_file = os.path.join(package_path, 'config', 'static_map.rviz')    
                                                                                    
    map_file = os.path.join(package_path, 'map', 'room.yaml')                 

    declare_use_sim_time_arg = DeclareLaunchArgument(                             
    'use_sim_time',                                                           
    default_value='true',                                                     
    description='是否使用仿真时间'                                            
)                                              

    map_server_node = Node(                                                         
        package='nav2_map_server',
        executable='map_server',
        name='map_server',                                                          
        output='screen',
        parameters=[                                                                
            {'yaml_filename': map_file},
            {'use_sim_time': LaunchConfiguration('use_sim_time')}
        ]
    )
                                                                                    
    lifecycle_manager_node = Node(
        package='nav2_lifecycle_manager',                                           
        executable='lifecycle_manager',                                             
        name='lifecycle_manager_map',
        output='screen',                                                            
        parameters=[
            {'use_sim_time': LaunchConfiguration('use_sim_time')},
            {'autostart': True},
            {'node_names': ['map_server']}
        ]                                                                           
    )

    rviz_node = Node(                                                               
          package='rviz2',
          executable='rviz2',
          name='rviz2',
          output='screen',
          arguments=['-d', rviz_config_file],
          parameters=[{'use_sim_time': False}]                                         
      )

    static_tf_node = Node(
          package='tf2_ros',
          executable='static_transform_publisher',
          name='map_to_odom_broadcaster',
          output='screen',                                                            
          arguments=['0', '0', '0', '0', '0', '0', 'map', 'odom']
      )                                                                                       
                                                                                    
    return LaunchDescription([                                                      
        map_server_node,                                                            
        lifecycle_manager_node,
        declare_use_sim_time_arg,
        #rviz_node,   
        #static_tf_node,                                                 
    ])          
