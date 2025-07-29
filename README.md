# BWCache: Accelerating Video Diffusion Transformers through Block-Wise Caching


BWCache is a training-free method to accelerate DiT-based video generation by dynamically caching and reusing features from DiT blocks across diffusion timesteps. This repository provides the implementation of BWCache adapted from the [VideoSys](https://github.com/NUS-HPC-AI-Lab/VideoSys/tree/v2.0.1) project, supporting multiple video diffusion models including OpenSora, OpenSora-Plan, and Latte.


## 🎯 Key Features

- **Up to 2.24× Speedup**: Achieves significant acceleration across multiple models
- **Quality Preservation**: Maintains comparable visual quality to baseline models
- **Multi-Model Support**: Compatible with OpenSora, OpenSora-Plan, and Latte
- **Plug-and-Play**: Seamlessly integrates into existing DiT-based pipelines
- **Training-Free**: No additional training or fine-tuning required

## 🏗️ Architecture

### Core Components

1. **BWCache Manager** (`videosys/core/bwcache_mgr.py`)
   - Manages caching configuration and decision logic
   - Implements similarity threshold-based feature reuse

2. **Adapted Transformers** (`videosys/models/transformers/`)
   - Modified DiT blocks with caching integration
   - Supports OpenSora, OpenSora-Plan, and Latte architectures

3. **Pipeline Integration** (`videosys/pipelines/`)
   - BWCache-enabled pipelines for each supported model
   - Configurable caching parameters per model


## 🛠️ Installation

### Prerequisites

- Python >= 3.10
- PyTorch >= 1.13 (We recommend to use a >2.0 version)
- CUDA >= 11.6

We strongly recommend using Anaconda to create a new environment (Python >= 3.10) to run our examples:

```shell
conda create -n bwcache python=3.10 -y
conda activate bwcache
```

### Setup

1. Clone the repository:
```bash
git clone <repository-url>
cd BWCache
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## 🚀 Usage

### Basic Usage

```python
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
```

## 📁 Project Structure

```
BWCache/
├── videosys/                    # Main VideoSys adaptation
│   ├── core/
│   │   └── bwcache_mgr.py      # BWCache manager implementation
│   ├── models/
│   │   └── transformers/       # Adapted DiT models
│   │       ├── open_sora_transformer_3d.py
│   │       ├── open_sora_plan_v110_transformer_3d.py
│   │       └── latte_transformer_3d.py
│   └── pipelines/              # BWCache-enabled pipelines
│       ├── open_sora/
│       ├── open_sora_plan/
│       └── latte/
└── eval/                       # Evaluation scripts
    └── bwcache/
        ├── experiments/        # Model-specific experiments
        │   ├── opensora.py     
        │   ├── opensora_plan.py 
        │   ├── latte.py        
        ├── common_metrics/     # Evaluation metrics 
        └── vbench/             # VBench evaluation tools
```

## 🔬 Evaluation

### Running Experiments

Navigate to the evaluation directory and run experiments for specific models:

```bash
cd eval/bwcache

# OpenSora evaluation
python experiments/opensora.py

# OpenSora-Plan evaluation
python experiments/opensora_plan.py

# Latte evaluation
python experiments/latte.py
```


## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.


## 🙏 Acknowledgments
This repository is built based on [VideoSys](https://github.com/NUS-HPC-AI-Lab/VideoSys/tree/v2.0.1), [Diffusers](https://github.com/huggingface/diffusers), [Open-Sora](https://github.com/hpcaitech/Open-Sora), [Open-Sora-Plan](https://github.com/PKU-YuanGroup/Open-Sora-Plan), [Latte](https://github.com/Vchitect/Latte). Thanks for their contributions!

