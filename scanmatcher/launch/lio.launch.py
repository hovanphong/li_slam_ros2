import os

import launch
import launch_ros.actions

from ament_index_python.packages import get_package_share_directory

def generate_launch_description():

    mapping_param_dir = launch.substitutions.LaunchConfiguration(
        'mapping_param_dir',
        default=os.path.join(
            get_package_share_directory('scanmatcher'),
            'param',
            'lio.yaml'))

    mapping = launch_ros.actions.Node(
        package='scanmatcher',
        executable='scanmatcher_node', # xu li khop quet lidar
        parameters=[mapping_param_dir],
        remappings=[
	    ('/input_cloud', '/velodyne_points'),
	    ('/imu/data', '/gpsimu_driver/imu_data')# co the dong nay bi du, co the xoa roi build lai
	],
        output='screen'
        )

    graphbasedslam = launch_ros.actions.Node(
        package='graph_based_slam',  
        executable='graph_based_slam_node',  # toi uu hoa ban do toan cuc
        parameters=[mapping_param_dir],
        output='screen'
        )

    tf = launch_ros.actions.Node(
        package='tf2_ros',
        executable='static_transform_publisher',  # thiet lap khung quan he toa do TF, publish 1 bien doi toa do co dinh giua hai khung
        arguments=['0','0','0','0','0','0','1','base_link','velodyne']   # base la khung cua robot, velod la khung cua cam bien lidar
        )

    imu_pre = launch_ros.actions.Node(
        package='scanmatcher',
        executable='imu_preintegration',  # Xu li du lieu IMU, node imu_preintegration phat data len topic odometry
        remappings=[('/odometry','/odom'),
        ('/imu/data', '/gpsimu_driver/imu_data')],
        parameters=[mapping_param_dir],
        output='screen'
        )

    img_pro = launch_ros.actions.Node(
        package='scanmatcher',
        executable='image_projection', # Chieu diem 3D tu lidar len anh
        remappings=[
        ('/input_cloud', '/velodyne_points')
    ],
        parameters=[mapping_param_dir],
        output='screen'
        )
    

    return launch.LaunchDescription([
        launch.actions.DeclareLaunchArgument(
            'mapping_param_dir',
            default_value=mapping_param_dir,
            description='Full path to mapping parameter file to load'),
        mapping,
        tf,
        imu_pre,
        img_pro,
        graphbasedslam,
            ])