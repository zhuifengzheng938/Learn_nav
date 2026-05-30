#include "rclcpp/rclcpp.hpp"
#include "nav2_msgs/action/navigate_to_pose.hpp"
#include "rclcpp_action/rclcpp_action.hpp"

class NavGoalPublisher : public rclcpp::Node
{
public:
  NavGoalPublisher() : Node("pub_pose_node")
  {
    client_ = rclcpp_action::create_client<nav2_msgs::action::NavigateToPose>(this,"/navigate_to_pose");
    timer_ = this->create_wall_timer(std::chrono::seconds(1), [this](){SendGoal();});
  }

private:
  void SendGoal()
  {
    if(!client_->wait_for_action_server(std::chrono::seconds(0)))
    {
        RCLCPP_INFO(get_logger(), "等待导航服务器");
        return;
    }

    timer_->cancel();

    auto goal = nav2_msgs::action::NavigateToPose::Goal();
    goal.pose.header.frame_id = "map";
    goal.pose.header.stamp = now();
    goal.pose.pose.position.x = 1.0;
    goal.pose.pose.position.y = 1.0;
    goal.pose.pose.orientation.w = 1.0;

    RCLCPP_INFO(get_logger(), "发送导航目标: (%.2f, %.2f)", 1.0, 1.0);
    client_->async_send_goal(goal);


  }
  rclcpp_action::Client<nav2_msgs::action::NavigateToPose>::SharedPtr client_;
  rclcpp::TimerBase::SharedPtr timer_;



};


 int main(int argc, char * argv[])
{
    rclcpp::init(argc, argv);
    rclcpp::spin(std::make_shared<NavGoalPublisher>());
    rclcpp::shutdown();
    return 0;
}
