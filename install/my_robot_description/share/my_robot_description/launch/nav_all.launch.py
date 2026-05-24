import os                                                                     
                                                                                
from ament_index_python.packages import get_package_share_directory           
from launch import LaunchDescription                                          
from launch.actions import IncludeLaunchDescription                           
from launch.launch_description_sources import PythonLaunchDescriptionSource  

def generate_launch_description():                                            
    package_path = get_package_share_directory('my_robot_description')
                                                                                
    gazebo_launch = IncludeLaunchDescription(                                 
          PythonLaunchDescriptionSource(                                        
              os.path.join(package_path, 'launch', 'gazebo_sim.launch.py')      
          ),                                                                    
          launch_arguments={                                                    
              'use_sim_time': 'true',                                           
          }.items()                                                             
      )     

    static_map_launch = IncludeLaunchDescription(                             
          PythonLaunchDescriptionSource(
              os.path.join(package_path, 'launch', 'static_map.launch.py')      
          ),                                                                    
          launch_arguments={                                                    
              'use_sim_time': 'true',                                           
          }.items()                                                             
      )         

    amcl_launch = IncludeLaunchDescription(                                   
          PythonLaunchDescriptionSource(
              os.path.join(package_path, 'launch', 'amcl.launch.py')            
          )                                                                     
      )                                                                

    nav2_launch = IncludeLaunchDescription(                                   
          PythonLaunchDescriptionSource(
              os.path.join(package_path, 'launch', 'nav2.launch.py')            
          )                                                                     
      )          

    return LaunchDescription([                                                
          gazebo_launch,
          static_map_launch,                                                    
          amcl_launch,                                                          
          nav2_launch,                                                          
      ])                                                                        
                                                                                                                                         

