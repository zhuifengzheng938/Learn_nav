#include "my_robot_description/straight_line_planner.hpp"

#include <utility>

#include "pluginlib/class_list_macros.hpp"

namespace my_robot_description
{

void StraightLinePlanner::configure(
  const rclcpp_lifecycle::LifecycleNode::WeakPtr & parent,
  std::string name, std::shared_ptr<tf2_ros::Buffer> tf,
  std::shared_ptr<nav2_costmap_2d::Costmap2DROS> costmap_ros)
{
  node_ = parent;
  tf_ = std::move(tf);
  costmap_ros_ = std::move(costmap_ros);
  name_ = std::move(name);
  global_frame_ = costmap_ros_->getGlobalFrameID();

  if (auto node = node_.lock()) {
    logger_ = node->get_logger();
  }

  RCLCPP_INFO(logger_, "Configured planner plugin: %s", name_.c_str());
}

void StraightLinePlanner::cleanup()
{
  RCLCPP_INFO(logger_, "Cleanup planner plugin: %s", name_.c_str());
  costmap_ros_.reset();
  tf_.reset();
  node_.reset();
}

void StraightLinePlanner::activate()
{
  RCLCPP_INFO(logger_, "Activate planner plugin: %s", name_.c_str());
}

void StraightLinePlanner::deactivate()
{
  RCLCPP_INFO(logger_, "Deactivate planner plugin: %s", name_.c_str());
}

nav_msgs::msg::Path StraightLinePlanner::createPlan(
  const geometry_msgs::msg::PoseStamped & start,
  const geometry_msgs::msg::PoseStamped & goal)
{
  nav_msgs::msg::Path path;
  path.header.frame_id = global_frame_;

  if (auto node = node_.lock()) {
    path.header.stamp = node->now();
  }
  
  RCLCPP_INFO(                                                                  
    logger_,                                                                    
    "[CHECK_BT] StraightLinePlanner createPlan called: start(%.2f, %.2f) goal(%.2f, %.2f)",
    start.pose.position.x,                                                      
    start.pose.position.y,                                                      
    goal.pose.position.x,                                                       
    goal.pose.position.y);           

  constexpr int steps = 10;
  for (int i = 0; i <= steps; ++i) {
    const double t = static_cast<double>(i) / static_cast<double>(steps);
    geometry_msgs::msg::PoseStamped pose;
    pose.header = path.header;
    pose.pose.position.x = start.pose.position.x + t * (goal.pose.position.x - start.pose.position.x);
    pose.pose.position.y = start.pose.position.y + t * (goal.pose.position.y - start.pose.position.y);
    pose.pose.position.z = start.pose.position.z + t * (goal.pose.position.z - start.pose.position.z);
    pose.pose.orientation = (i == steps) ? goal.pose.orientation : start.pose.orientation;
    path.poses.push_back(pose);
  }

  return path;
}

}  // namespace my_robot_description

// 这一行把“实现层”注册进 pluginlib 的“注册层”。
PLUGINLIB_EXPORT_CLASS(my_robot_description::StraightLinePlanner, nav2_core::GlobalPlanner)
