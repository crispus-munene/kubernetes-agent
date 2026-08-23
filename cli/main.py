from core import KubectlExecutor
import sys
import argparse

def main():
    parser= argparse.ArgumentParser(description="Interactive Kubernetes Chat")
    parser.add_argument('--context', '-c', help= "Kubernetes context to use")
    args= parser.parse_args()

    if not args.context:
        print("Error: Kubernetes context is required")
        print("Usage: k8s-ai-cli --context <kube context>")
        sys.exit(1)

    kubectl_executor= KubectlExecutor(context=args.context)

    msg = f"Interactive Kubernetes chat (using context: {args.context}). Type 'exit' to quit."
    print(f"{msg}\n{'-' * len(msg)}")

    messages=[]

    while(user_input:= input("You: ")).lower() != "exit":
        messages.append({"role": "user", "parts": [{"text": user_input}]})
        response= kubectl_executor.send_messages(messages=messages)
        print(f"🤖 AI: {response}\n-----------")

if __name__ == "__main__":
    main()