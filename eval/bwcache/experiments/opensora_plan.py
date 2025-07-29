import sys
sys.path.append("../../")
from utils import generate_func, read_prompt_list

from videosys import OpenSoraPlanConfig, VideoSysEngine, OpenSoraPlanBWCacheConfig


def eval_base(prompt_list):
    config = OpenSoraPlanConfig(version="v110", transformer_type="65x512x512")
    engine = VideoSysEngine(config)
    generate_func(engine, prompt_list, "./samples/opensoraplan_base", loop=5)


def eval_bwcache(prompt_list):
    bwcache_config = OpenSoraPlanBWCacheConfig(thresh=0.15,reuse_interval=5,last_step=5)
    config = OpenSoraPlanConfig(enable_bwcache=True,bwcache_config=bwcache_config,version="v110", transformer_type="65x512x512")
    engine = VideoSysEngine(config)
    generate_func(engine, prompt_list, "./samples/opensora_plan_bwcache", loop=5)


if __name__ == "__main__":
    prompt_list = read_prompt_list("vbench/VBench_full_info.json")
    # eval_base(prompt_list)
    eval_bwcache(prompt_list)
