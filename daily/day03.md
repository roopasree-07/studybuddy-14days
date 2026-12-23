# Day 3 - Open and Closed Models: Groq, Ollama and LangChain Ecosystem

## 1. What I Learned

Today, I learned about different types of Large Language Models (LLMs), how to run models locally and in the cloud, and how to compare their performance.

### Open-Weight Models

Open-weight models allow developers to download model weights and run models on their own systems, subject to their respective licences.

Examples:
- Llama – Meta
- Gemma – Google
- Mistral – Mistral AI

**Advantages:**
- Can run locally.
- More control over the model.
- Better control over data privacy when running entirely offline.

### Closed Models

Closed models do not publicly provide their complete model weights for downloading and modification. They are generally accessed through APIs or provider platforms.

Examples:
- GPT – OpenAI
- Gemini – Google
- Claude – Anthropic

**Advantages:**
- Easy API integration.
- No need to download large models.
- Infrastructure is managed by the provider.

## 2. Groq vs Ollama

### Groq

Groq is a cloud-based AI inference platform that allows developers to run LLMs through APIs.

### Ollama

Ollama is a tool that allows developers to download and run open-weight LLMs locally on their computers.

### Comparison

| Feature | Groq | Ollama |
|---|---|---|
| Execution | Cloud | Local |
| Internet | Required | Not required for local inference |
| Privacy | Prompts are sent to cloud | Can keep prompts local |
| Speed | Depends on cloud model and service | Depends on local hardware |
| Cost | Free limits and paid usage | Hardware and electricity costs |

## 3. How to Compare LLMs

I learned that models should be evaluated using the following factors:

1. **Answer Quality:** Accuracy, relevance and clarity of the response.
2. **Speed:** Time taken to generate an answer.
3. **Cost:** Cost of using the model.
4. **Context Window:** Amount of information a model can process.
5. **Free Limits:** Usage restrictions on free plans.

A larger model is not always the best choice. The right model depends on the application's requirements.

## 4. LangChain Ecosystem

I explored the important components of the LangChain ecosystem.

- **langchain-core:** Provides fundamental building blocks such as messages, prompts and model interfaces.
- **langchain:** Provides higher-level tools for building LLM applications.
- **langchain-groq:** Integration package for connecting LangChain with Groq.
- **langchain-ollama:** Integration package for connecting LangChain with Ollama.
- **LangGraph:** Helps build stateful, multi-step AI workflows and agents.
- **LangSmith:** Helps trace, monitor, debug and evaluate LLM applications.

## 5. Model Comparison Experiment

I experimented with three models using the same prompts to compare their response quality and speed.

### Prompts Used

1. What is Generative AI? Explain in one line.
2. Explain Machine Learning with one real-life example.
3. What is the difference between AI and Deep Learning?

### Comparison Table

| Model | Prompt | Time (seconds) | Quality (1-5) |
|---|---|---|---|
| Large Groq | Generative AI | [Actual time] | [Actual score] |
| Small Groq | Generative AI | [Actual time] | [Actual score] |
| Local Ollama | Generative AI | [Actual time] | [Actual score] |
| Large Groq | Machine Learning | [Actual time] | [Actual score] |
| Small Groq | Machine Learning | [Actual time] | [Actual score] |
| Local Ollama | Machine Learning | [Actual time] | [Actual score] |
| Large Groq | AI vs Deep Learning | [Actual time] | [Actual score] |
| Small Groq | AI vs Deep Learning | [Actual time] | [Actual score] |
| Local Ollama | AI vs Deep Learning | [Actual time] | [Actual score] |

**Quality Scoring:**

- 1 – Very Poor
- 2 – Poor
- 3 – Average
- 4 – Good
- 5 – Excellent

## 6. Practical Implementation – StudyBuddy

I updated the `get_llm()` function to support both Groq and Ollama.

The application reads the `LLM_PROVIDER` environment variable from the `.env` file and returns the selected model.

Example configuration:

```env
LLM_PROVIDER=groq
GROQ_MODEL=openai/gpt-oss-120b
OLLAMA_MODEL=llama3.2
```

To switch to Ollama:

```env
LLM_PROVIDER=ollama
```

This makes the application flexible because the model provider can be changed without modifying the rest of the StudyBuddy application, provided it uses the common LangChain model interface.

## 7. My Conclusion

This experiment helped me understand that different LLMs have different strengths in terms of speed, answer quality, privacy and cost.

For StudyBuddy, I selected **[Your Selected Model]** because **[Your actual reason based on the experiment]**.

I learned that choosing an LLM is not just about selecting the largest or most powerful model. It is about choosing the model that best suits the application's requirements.

## 8. Challenges Faced

- Understanding the difference between open-weight and closed models.
- Setting up Ollama and downloading a local model.
- Installing and configuring the `langchain-ollama` package.
- Connecting different models through a common `get_llm()` function.
- Comparing model response times and answer quality.

I resolved the missing package issue by installing `langchain-ollama` in my Python virtual environment.

## 9. Key Takeaway

Today, I learned how to experiment with different LLM providers, compare their performance and switch between cloud-based and locally running models using LangChain.

**The main takeaway: Build applications that are flexible enough to switch models without rewriting the entire application.**
