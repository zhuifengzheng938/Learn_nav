#ifndef LEARN_CUSTOM_PLUGINS__CUSTOM_PLANNER_HPP_
#define LEARN_CUSTOM_PLUGINS__CUSTOM_PLANNER_HPP_

#include <string>
#include <memory>
#include "nav2_core/global_planner.hpp"
#include "nav2_costmap_2d/costmap_2d.hpp"
#include "geometry_msgs/msg/pose_stamped.hpp"
#include "nav_msgs/msg/path.hpp"
#include "rclcpp/rclcpp.hpp"
#include "rclcpp_lifecycle/lifecycle_node.hpp"
#include "tf2_ros/buffer.h"


namespace nav2_custom_planner
{

class CustomPlanner : public nav2_core::GlobalPlanner
{
public:
  CustomPlanner() = default;
  ~CustomPlanner() override = default;

  void configure(
    const rclcpp_lifecycle::LifecycleNode::WeakPtr & parent,
    std::string name, std::shared_ptr<tf2_ros::Buffer> tf,
    std::shared_ptr<nav2_costmap_2d::Costmap2DROS> costmap_ros) override;

  void cleanup() override;
  void activate() override;                                              
  void deactivate() override;    

  nav_msgs::msg::Path createPlan(
    const geometry_msgs::msg::PoseStamped & start,
    const geometry_msgs::msg::PoseStamped & goal) override;

private:
  std::shared_ptr<tf2_ros::Buffer> tf_;
  rclcpp_lifecycle::LifecycleNode::WeakPtr node_;
  std::string name_;
  nav2_costmap_2d::Costmap2D * costmap_;      
  std::string global_frame_;     
  double interpolation_resolution_ = 0.1;         





};

}













#endif