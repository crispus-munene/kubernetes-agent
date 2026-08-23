# Kubernetes AI Agent
## Description
A simple kubernetes AI agent that allows developers to debug, create and manage pods in a kubernetes cluster.

## Implementation
### 1. Tools
`kubectl`: Executes a command against the current kubernetes cluster.

### 2. Agent Loop
`send_messages()` method is the agent loop. It sends messages to the Gemini API, receives responses and executes the command. The method runs recursively, until the LLM no longer calls tools. Other production methods can be implemented.

### 3. LLM
- The agent agent uses Gemini 3.1 Flash Lite as the language model.

## Running The Agent

1. Create a local kubernetes cluster on your device.

2. Clone the project:
`
git clone https://github.com/crispus-munene/kubernetes-agent.git
`
3. Sync the dependencies:
`uv sync`
4. Set `GEMINI_API_KEY` variable in a `.env` file in the project
5. Run `python -m cli.main --context <your-k8s-context>`