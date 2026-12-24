from moveit_configs_utils import MoveItConfigsBuilder
from moveit_configs_utils.launches import generate_setup_assistant_launch


def generate_launch_description():
    moveit_config = MoveItConfigsBuilder("cr5af_robot", package_name="cr5af_moveit").to_moveit_configs()
    return generate_setup_assistant_launch(moveit_config)
