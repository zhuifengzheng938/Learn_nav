import os
                                                                                       
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription                                                 
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource          

                                                                                    
def append_env_path(env_name, new_path):
    old_value = os.environ.get(env_name, '')
    if old_value:                                                                    
        return f'{new_path}:{old_value}'                                             
    return new_path                                                                  
                                                                                    
                
def generate_launch_description():
    pb2025_pkg_path = get_package_share_directory('pb2025_robot_description')

    pb2025_models_path = os.path.join(pb2025_pkg_path, 'resource', 'models')         
    rmoss_models_path = os.path.join(
        '/home/ubuntu22/ros_ws/src/pb2025_robot_description',                        
        'rmoss_gz_resources',                                                        
        'resource',                                                                  
        'models'                                                                     
    )                                                                                
                
    combined_models_path = f'{pb2025_models_path}:{rmoss_models_path}'

    os.environ['SDF_PATH'] = append_env_path('SDF_PATH', combined_models_path)       
    os.environ['IGN_FILE_PATH'] = append_env_path('IGN_FILE_PATH',
combined_models_path)                                                                
    os.environ['IGN_GAZEBO_RESOURCE_PATH'] = append_env_path(
        'IGN_GAZEBO_RESOURCE_PATH',                                                  
        combined_models_path                                                         
    )                                                                                
                                                                                    
    pb2025_launch = IncludeLaunchDescription(                                        
        PythonLaunchDescriptionSource(
            os.path.join(pb2025_pkg_path, 'launch', 'robot_description_launch.py')   
        ),                                                                           
        launch_arguments={                                                           
            'use_sim_time': 'false',                                                 
            'use_rviz': 'true',                                                      
            'robot_name': 'pb2025_sentry_robot',                                     
        }.items()                                                                    
    )           
                                                                                    
    return LaunchDescription([                                                       
        pb2025_launch,
    ])                                  