# Summary: 2026-11-22_16-06-21Z_Single_CoordinateActivationSteeringforControllable.md
Saved: 2026-11-27 21:50
Source: 2026-11-22_16-06-21Z_Single_CoordinateActivationSteeringforControllable.md
Model: None

---

## Summary
The paper investigates whether the interpersonal conversational stance of a language model can be controlled by steering a single neuron, without the need for fine-tuning. Specifically, the authors explore the control of a "distant crush" stance—a chatbot character that is guarded, intermittently warm, and inconsistent. By identifying and manipulating a specific neuron in the Qwen3.5 4B model, the authors demonstrate that this stance can be personalized and adjusted dynamically during a conversation. 

## Key Contributions
- Demonstrates that a single neuron (neuron 7515 in layer 9 of Qwen3.5 4B) can be used to control a complex interpersonal stance.
- Shows that increasing the activation of this specific neuron makes the model's replies more distant, a change rated as stronger than interventions on randomly selected neurons.
- Proves that the direction of the intervention can be toggled between messages to shift the model's conversational style dynamically between warmer and more distant styles.

## Methodology
The authors began by identifying a candidate neuron for controlling the "distant crush" stance. They did this by contrasting activations on hand-written guarded and eager replies. Once neuron 7515 of layer 9 was identified, they manipulated its activation to observe the resulting changes in the model's output. The effectiveness of this single-coordinate activation steering was then evaluated using three different language models and a blind human comparison. Finally, the authors tested the dynamic nature of the intervention by changing the direction of the steering between messages.

## Results
Increasing the activation of neuron 7515 resulted in the model's replies becoming more distant. Three language models rated this change as significantly stronger than the effects observed when randomly selected neurons were altered. A blind human comparison also supported these findings, confirming the perceptible shift in the model's interpersonal stance. Additionally, by changing the direction of the intervention between messages, the authors successfully shifted the model's replies back and forth between warmer and more distant styles.

## Significance
This research matters because it addresses the fragility and nonspecificity of many published single-neuron steering recipes. It proves that complex, nuanced interpersonal stances—such as a guarded or inconsistent character—can be controlled in language models without any fine-tuning. This opens up new possibilities for personalizing conversational agents and controlling their behavioral quirks dynamically in real-time.

## Related Concepts
- Single-coordinate activation steering
- Controllable social stance
- Language model personalization
- Neuron identification and contrasting activations
- Conversational style shifting
- Qwen3.5 4B model

## Original Paper
[arXiv:2611.29578v1](https://arxiv.org/abs/2611.29578v1)
