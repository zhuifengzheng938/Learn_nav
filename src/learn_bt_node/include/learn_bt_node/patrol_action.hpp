#ifndef LEARN_BT_NODE__PATROL_ACTION_HPP_
#define LEARN_BT_NODE__PATROL_ACTION_HPP_

#include <string>
#include <vector>

#include "behaviortree_cpp_v3/action_node.h"
#include "geometry_msgs/msg/pose_stamped.hpp"

namespace learn_bt_node
{

    class PatrolAction : public BT::SyncActionNode
    {
    public:
      PatrolAction(const std::string & name, const BT::NodeConfiguration & conf);

      BT::NodeStatus tick() override;

      static BT::PortsList providedPorts()
      {
        return {};
      }

      private:
        std::vector<geometry_msgs::msg::PoseStamped> waypoints_;
        size_t current_index_ = 0;
    };
}

#endif