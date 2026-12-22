## Challenge Results
Successfully tested three system personalities.

1. Patient Teacher:
Explained AI using simple language and voice assistant examples.

2. Strict Examiner:
Provided a formal definition and Netflix recommendation example.

3. Cricket Friend:
Explained AI through cricket analogies using Robo-Rohit.

## Key Observation
The same LLM generated different responses
based on the system instructions.
This helped me understand system prompting.


## Temperature Experiment
Question: Explain AI using a funny cricket example.

- Temperature 0: The response was more controlled and structured.
- Temperature 1: The response used more varied and creative expressions.

Observation:
Temperature influences the variation in LLM responses.
Higher temperature can produce more diverse outputs.

Note: Responses were truncated because max_tokens was set to 250.
