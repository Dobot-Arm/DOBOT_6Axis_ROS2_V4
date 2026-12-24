from moveit_configs_utils import MoveItConfigsBuilder
from moveit_configs_utils.launches import generate_moveit_rviz_launch


def generate_launch_description():
    moveit_config = MoveItConfigsBuilder("cr20af_robot", package_name="cr20af_moveit").to_moveit_configs()
    return generate_moveit_rviz_launch(moveit_config)
