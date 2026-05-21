import os                              
                                                                                
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription                                          
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource   
from launch.substitutions import Command, LaunchConfiguration
from launch_ros.actions import Node    
from launch_ros.parameter_descriptions import ParameterValue                  
                                         
                                                                                
def generate_launch_description():
    package_name = 'my_robot_description'
    package_path = get_package_share_directory(package_name)

    default_model_path = os.path.join(package_path, 'urdf', 'robot.urdf.xacro')
    default_world_path = os.path.join(package_path, 'world', 'custom_room.world')
    default_rviz_config_path = os.path.join(package_path, 'config',
  'gazebo_test.rviz')     

    declare_model_arg = DeclareLaunchArgument(
        'model',
        default_value=default_model_path,
        description='xacro 文件的绝对路径'
    )
    declare_world_arg = DeclareLaunchArgument(
        'world',
        default_value=default_world_path,
        description='Gazebo world 文件的绝对路径'
    )

    declare_rviz_arg = DeclareLaunchArgument(                                 
          'rvizconfig',
          default_value=default_rviz_config_path,                               
          description='RViz 配置文件的绝对路径'
      )

    declare_use_sim_time_arg = DeclareLaunchArgument(
        'use_sim_time',
        default_value='true',
        description="是否使用仿真时间"
    )

    robot_description = ParameterValue(
        Command(['xacro', ' ',LaunchConfiguration('model')]),
        value_type=str
    )

    robot_state_publisher_node = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        name='robot_state_publisher',
        parameters=[{'robot_description': robot_description,'use_sim_time':LaunchConfiguration('use_sim_time')}
                    ],
        output='screen'
    )

    joint_state_publisher_node = Node(                                            
      package='joint_state_publisher',                                          
      executable='joint_state_publisher',                                       
      name='joint_state_publisher',
      parameters=[{'use_sim_time': LaunchConfiguration('use_sim_time')}],
      output='screen'                                                           
  )


    gazebo_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(
                get_package_share_directory('gazebo_ros'),
                'launch',
                'gazebo.launch.py'
            )
        ),
        launch_arguments={
            'world': LaunchConfiguration('world'),
            'verbose':'true',
        }.items()
    )

    spawn_entity_node = Node(
        package='gazebo_ros',
        executable='spawn_entity.py',
        arguments=[
            '-topic', 'robot_description',
            '-entity', 'my_robot',
            '-x','-4.0',
            '-y','0.0',
            '-z','0.2'
            
        ],
        output='screen'
    )
    rviz_node = Node(                                                         
        package='rviz2',
        executable='rviz2',
        name='rviz2',
        arguments=['-d', LaunchConfiguration('rvizconfig')],                  
        parameters=[{'use_sim_time': LaunchConfiguration('use_sim_time')}],   
        output='screen'                                                       
    )                  

    return LaunchDescription([
        declare_use_sim_time_arg,
        declare_rviz_arg,
        declare_model_arg,
        declare_world_arg,
        robot_state_publisher_node,
        joint_state_publisher_node,    
        gazebo_launch,
        spawn_entity_node,
        rviz_node
    ])
            