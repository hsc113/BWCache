import sys
sys.path.append("../../")
from utils import generate_func, read_prompt_list

from videosys import OpenSoraConfig, VideoSysEngine, OpenSoraBWCacheConfig

def eval_base(prompt_list):
    config = OpenSoraConfig()
    engine = VideoSysEngine(config)
    generate_func(engine, prompt_list, "./samples/opensora_base", loop=5)


def eval_bwcache(prompt_list):
    bwcache_config = OpenSoraBWCacheConfig(thresh=0.15,reuse_interval=3,last_step=1/2)
    config = OpenSoraConfig(enable_bwcache=True,bwcache_config=bwcache_config)
    engine = VideoSysEngine(config)
    generate_func(engine, prompt_list, "./samples/opensora_bwcache", loop=5)


if __name__ == "__main__":
    prompt_list = read_prompt_list("vbench/VBench_full_info.json")
    # eval_base(prompt_list)
    eval_bwcache(prompt_list)