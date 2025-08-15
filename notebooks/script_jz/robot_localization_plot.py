# %%
# conda 环境搭建
# 1. conda create --name  rb python=3.10
# 2. conda activate rb
# 3. cd PATH_TO_EVO
# 4. 源码安装：pip install --editable .

# %%
from evo.core import metrics
from evo.core.units import Unit
from evo.tools import log
log.configure_logging(verbose=True, debug=True, silent=False)
from evo.tools import file_interface
from evo.core import trajectory
from rosbags.rosbag1 import Reader as Rosbag1Reader
import argparse
import logging
from evo.main_traj import run as main_traj_run

# %%
logger = logging.getLogger('logger_rbot_localization_analysis')
SEP = "-" * 80

# %%
# 1. 读入bag文件中的数据
bag_file_name = '/mnt/hgfs/dataset2/perception_dataset/pallet_full_test/2_processed.bag'
data_map = {
    "ground_truth": "/iplus_perception/cp/pose_with_cov/wMe",
    "wMe_src": "/iplus_perception/fp/pose/wMe_src",
    "wMe_filtered": "/iplus_perception/fp/pose/wMe_filtered",
    "wMe_filtered_with_mp":"/iplus_perception/fp/pose/wMe_filtered_pose_with_mp",
    "wMe_filtered_without_mp": "/iplus_perception/fp/pose/wMe_filtered_pose_without_mp"
}
traj_map = {}

bag = Rosbag1Reader(bag_file_name)  # type: ignore
try:
    bag.open()
    for topic in data_map:
        traj_map[topic] = file_interface.read_bag_trajectory(bag, data_map[topic], cache_tf_tree=True)
finally:
    bag.close()

# %%
# 2. 画出各自轨迹
def plot_trajectories_modify(traj, args):
    if args.project_to_plane:
        plane = trajectory.Plane(args.project_to_plane)
        logger.debug(SEP)
        logger.debug("Projecting trajectories to %s plane.", plane.value)
        traj.project(plane)



default_args = argparse.Namespace()
default_args.subcommand='bag'
default_args.full_check=False
default_args.correct_scale=False
default_args.n_to_align=-1
default_args.sync=False
default_args.transform_left=None
default_args.transform_right=None
default_args.propagate_transform=False
default_args.invert_transform=False
default_args.ref=None
default_args.t_offset=0.0
default_args.t_max_diff=0.01
default_args.merge=False
default_args.project_to_plane=None
default_args.downsample=None
default_args.motion_filter=None
default_args.align=False
default_args.align_origin=False
default_args.plot=True
default_args.plot_relative_time=False
default_args.plot_mode='xy'
default_args.ros_map_yaml=None
default_args.map_tile=None
default_args.save_plot=None
default_args.save_table=None
default_args.serialize_plot=None
default_args.save_as_tum=False
default_args.save_as_kitti=False
default_args.save_as_bag=False
default_args.save_as_bag2=False
default_args.logfile=None
default_args.no_warnings=False
default_args.verbose=False
default_args.show_full_names=False
default_args.silent=False
default_args.debug=False
default_args.config=None
default_args.bag='/mnt/hgfs/dataset2/perception_dataset/pallet_full_test/2_processed.bag'
default_args.topics=['/iplus_perception/cp/pose_with_cov/wMe']
default_args.all_topics=False

args = default_args
args.plot = True
args.project_to_plane = 'xy'
main_traj_run(args)


# %% [markdown]
# # 2. 时间戳对齐
# 

# %% [markdown]
# # 4. 绝对误差计算

# %% [markdown]
# # 5. 相对误差计算

# %% [markdown]
# 

# %%



