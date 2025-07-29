from videosys import OpenSoraConfig, VideoSysEngine, OpenSoraBWCacheConfig

# Configure BWCache
bwcache_config = OpenSoraBWCacheConfig(
    thresh=0.15,        # Similarity threshold
    reuse_interval=3,   # Reuse interval
    last_step=1/2       # Last step ratio for recomputation
)

# Initialize pipeline with BWCache
config = OpenSoraConfig(
    enable_bwcache=True,
    bwcache_config=bwcache_config
)
engine = VideoSysEngine(config)

# Generate video
prompt="Sunset over the sea."
video = engine.generate(
    prompt=prompt,
    resolution="480p",
    aspect_ratio="9:16",
    num_frames="2s",
    seed=-1,
).video[0]

# Save video
engine.save_video(video, f"./outputs/{prompt}.mp4")