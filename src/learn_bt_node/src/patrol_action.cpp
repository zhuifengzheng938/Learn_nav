#include "learn_bt_node/patrol_action.hpp"
#include "behaviortree_cpp_v3/bt_factory.h"

namespace learn_bt_node
{

    PatrolAction::PatrolAction(
        const std::string & name,
        const BT::NodeConfiguration & conf)
        : BT::SyncActionNode(name, conf)
        {
            geometry_msgs::msg::PoseStamped wp;

            wp.header.frame_id = "map";
            wp.pose.orientation.w = 1.0;

            // 航点1: (1.0, 1.0)                                                    
            wp.pose.position.x = 1.0;                                               
            wp.pose.position.y = 1.0;                                               
            waypoints_.push_back(wp);                                               
                                                                                    
            // 航点2: (2.0, 0.0)                                                    
            wp.pose.position.x = 2.0;                                               
            wp.pose.position.y = 0.0;                                               
            waypoints_.push_back(wp);                                               
                                                                                    
            // 航点3: (1.0, -1.0)                                                   
            wp.pose.position.y = -1.0;                                              
            waypoints_.push_back(wp);           
        }

    BT::NodeStatus PatrolAction::tick() 
    {
        if(waypoints_.empty())
        {
            return BT::NodeStatus::FAILURE;
        }

        config().blackboard->set("goal", waypoints_[current_index_]);
        current_index_ = (current_index_ + 1) % waypoints_.size();
        return BT::NodeStatus::SUCCESS;
    }


    
}

BT_REGISTER_NODES(factory)                                                
{               
factory.registerNodeType<learn_bt_node::PatrolAction>("PatrolAction");  
}         