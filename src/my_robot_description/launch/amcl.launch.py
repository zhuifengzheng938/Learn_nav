import os                                                                    
                                                                               
from ament_index_python.packages import get_package_share_directory          
from launch import LaunchDescription                                         
from launch_ros.actions import Node    


def generate_launch_description():
    package_name = 'my_robot_description'
    package_path = get_package_share_directory(package_name)
                
    amcl_config_file = os.path.join(package_path, 'config', 'amcl.yaml')
                                                                            
    amcl_node = Node(   
        package='nav2_amcl',                                                 
        executable='amcl',             
        name='amcl',                                                         
        output='screen',               
        parameters=[amcl_config_file, {'use_sim_time': True}]                
    )                                  
                        
    lifecycle_manager_node = Node(
        package='nav2_lifecycle_manager',                                    
        executable='lifecycle_manager',                                      
        name='lifecycle_manager_localization',                               
        output='screen',                                                     
        parameters=[                                                         
            {'use_sim_time': True},    
            {'autostart': True},                                             
            {'node_names': ['amcl']}                                         
        ]               
    )                                                                        
                                                                            
    return LaunchDescription([                                               
        amcl_node,                                                           
        lifecycle_manager_node,                                              
    ])                                