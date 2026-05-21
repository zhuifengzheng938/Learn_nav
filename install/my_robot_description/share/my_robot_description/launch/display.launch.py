import os                                                                     
                                                                                
from ament_index_python.packages import get_package_share_directory           
from launch import LaunchDescription                                          
from launch.actions import DeclareLaunchArgument                              
from launch.substitutions import Command, LaunchConfiguration                 
from launch_ros.actions import Node                                           
from launch_ros.parameter_descriptions import ParameterValue

def generate_launch_description():
      package_name = 'my_robot_description'
                                                                                
      package_path = get_package_share_directory(package_name)                  
      default_model_path = os.path.join(package_path, 'urdf',                   
  'robot.urdf.xacro')

      declare_use_sim_time_arg = DeclareLaunchArgument(
            'use_sim_time',
            default_value='false',
            description='是否使用仿真时间'
      )  

      default_rviz_config_path = os.path.join(
            package_path,
            'config',
            'display.rviz'

      )

      declare_rviz_config_arg = DeclareLaunchArgument(
            'rvizconfig',
            default_value=default_rviz_config_path,
            description="Rivz配置文件的绝对路径"

      )                                                         
                  
      declare_model_arg = DeclareLaunchArgument(                                
          'model',
          default_value=default_model_path,                                     
          description='xacro 文件的绝对路径'
      )
                                                                                
      robot_description = ParameterValue(
          Command(['xacro', ' ', LaunchConfiguration('model')]),                
          value_type=str
      )

      joint_state_publisher_node = Node(                                        
          package='joint_state_publisher',
          executable='joint_state_publisher',                               
          name='joint_state_publisher',
          parameters=[{'robot_description': robot_description},
                      {'use_sim_time': LaunchConfiguration('use_sim_time')}]
      )                                                                         
                  
      robot_state_publisher_node = Node(
          package='robot_state_publisher',
          executable='robot_state_publisher',                                   
          name='robot_state_publisher',
          parameters=[{'robot_description': robot_description},
                      {'use_sim_time': LaunchConfiguration('use_sim_time')}],                
          output='screen'                                                       
      )

      default_rviz_config_path=os.path.join(
            package_path,
            'config',
            'display.rviz'
      )                                                                         
                                                                                
      rviz_node = Node(
          package='rviz2',                                                      
          executable='rviz2',                                                   
          name='rviz2',
          arguments=['-d',LaunchConfiguration('rvizconfig')],
          parameters=[{{'use_sim_time': LaunchConfiguration('use_sim_time')}}],                                                         
          output='screen'                                                       
      )                                                                         
                  
      return LaunchDescription([   
          declare_use_sim_time_arg,                                             
          declare_model_arg,
          declare_rviz_config_arg,
          joint_state_publisher_node,                                           
          robot_state_publisher_node,                                           
          rviz_node                                                             
      ])                      