#include "scanmatcher/scanmatcher_component.h"
#include <rclcpp/rclcpp.hpp>

int main(int argc, char * argv[])
{
  rclcpp::init(argc, argv);
  rclcpp::NodeOptions options;
  options.use_intra_process_comms(true);
  rclcpp::spin(std::make_shared<graphslam::ScanMatcherComponent>(options));
  rclcpp::shutdown();
  return 0;  
  // xu li khop quet lidar, nhan du lieu tu IMU va lidar ->scan matching  --> cap nhat odom or map de slam xu li tieps
}
