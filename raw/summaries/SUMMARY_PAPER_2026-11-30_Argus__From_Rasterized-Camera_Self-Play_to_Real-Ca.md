---
title: Argus: From Rasterized-Camera Self-Play to Real-Camera Driving
url: http://arxiv.org/abs/2611.37876v1
type: paper-summary
date: 2026-11-30
source_paper: 2026-11-27_18-28-46Z_Argus_FromRasterized_CameraSelf_PlaytoReal_CameraD.md
generated_at: 2026-11-30 21:31
model: qwen3.8-flash-next-iq3_xxs
---

## Summary
Argus is a camera-based driving policy that inherits its driving skills from Argus-Raster, a raster policy trained by self-play reinforcement learning with single-agent PPO in logged scenes interleaved near the end of training. Only its pretrained image encoder is aligned, learning to match Argus-Raster's features on a raster twin of each scene drawn from perception labels, so the driving itself comes from 5M hours of simulated RL rather than camera data. The result is a policy that, aligned on only 2.2 hours of reconstructed camera views, already beats the best camera planner on AlpaSim PAI, and on 25 hours outperforms every compared camera policy in closed loop on AlpaSim and HUGSIM.

## Key Takeaways
- Cheap raster observations can stand in for realistic images: rasterized views capture what driving mostly depends on (the road, lanes, road users, and traffic lights) at a fraction of the cost of realistic images, and through a pretrained image encoder such as DINOv3 a real camera image resembles its raster, enabling transfer from simulation to real cameras.
- Alignment is narrow and data-efficient: only the pretrained image encoder is trained, to match Argus-Raster's features on a raster twin of the scene derived from perception labels, while the driving skill comes from 5M hours of simulated self-play RL, so Argus needs very little camera data.
- Strong closed-loop results with little data: with 2.2 hours of reconstructed views Argus beats the best camera planner on AlpaSim PAI (a model trained on 1,800 hours of driving); with 25 hours it beats every compared camera policy on AlpaSim and HUGSIM by 5.8 points on PAI and 4.9 on nuPlan, and Argus+, with a larger image backbone, leads on AlpaSim, HUGSIM, NavSafe-∞, and Odyssey with 87.3 on PA

## Original Paper Reference
- **Source**: [Original Paper](http://arxiv.org/abs/2611.37876v1)
