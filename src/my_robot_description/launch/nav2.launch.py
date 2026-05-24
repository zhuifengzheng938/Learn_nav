import os                                             
                                                                                          
from ament_index_python.packages import get_package_share_directory                     
from launch import LaunchDescription                                                    
from launch.actions import IncludeLaunchDescription                                     
from launch.launch_description_sources import PythonLaunchDescriptionSource
                                                                                        
                                                                                        
def generate_launch_description():                                                      
    package_name = 'my_robot_description'                                               
    package_path = get_package_share_directory(package_name)                            
                                                                                    
    nav2_bringup_dir = get_package_share_directory('nav2_bringup')                      
                                                                                    
    #map_file = os.path.join(package_path, 'map', 'room.yaml')                           
    nav2_params_file = os.path.join(package_path, 'config', 'nav2_params.yaml')     
                                                                                        
    nav2_bringup = IncludeLaunchDescription(                                            
        PythonLaunchDescriptionSource(                                                  
            os.path.join(nav2_bringup_dir, 'launch', 'navigation_launch.py')               
        ),                                                                              
        launch_arguments={                                                              
            #'map': map_file,                                                            
            'use_sim_time': 'true',                                                 
            'params_file': nav2_params_file,                                            
        }.items()
    )                                                                                   
                                                                                    
    return LaunchDescription([                                                          
        nav2_bringup                                                                
    ])
