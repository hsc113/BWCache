import sys
sys.path.append("../../")
from utils import generate_func, read_prompt_list

from videosys import LatteConfig, VideoSysEngine, LatteBWCacheConfig


def eval_base(prompt_list):
    config = LatteConfig()
    engine = VideoSysEngine(config)
    generate_func(engine, prompt_list, "./samples/latte_base", loop=5)


def eval_bwcache(prompt_list):
    bwcache_config = LatteBWCacheConfig(thresh=0.10,reuse_interval=4,last_step=5)
    config = LatteConfig(enable_bwcache=True,bwcache_config=bwcache_config)
    engine = VideoSysEngine(config)
    generate_func(engine, prompt_list, "./samples/latte_bwcache", loop=5)  


if __name__ == "__main__":
    prompt_list = read_prompt_list("vbench/VBench_full_info.json")
    # eval_base(prompt_list)
    eval_bwcache(prompt_list)