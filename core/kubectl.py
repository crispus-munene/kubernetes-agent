import json
import os
from typing import List, Dict, Any
import subprocess
from google.genai import Client, types
from dotenv import load_dotenv

class KubectlExecutor:
    load_dotenv()

    def __init__(self, context: str=None):
        self.context=None
        self.client= Client(api_key=os.getenv("GEMINI_API_KEY"))
        self.model_name= "gemini-3.1-flash-lite"

        self.tools= [
            {
                "function_declarations": [
                    {
                        "name": "kubectl",
                        "description": "execute a kubectl command against the k8s cluster",
                        "parameters": {
                            "type": "object",
                            "properties": {
                                "cmd": {
                                    "type": "string",
                                    "description": "the kubectl command to execute (without kubectl, just the arguments). For example, 'get pods'"
                                }
                            },
                            "required": ["cmd"]
                        }
                    }
                ]
            }
        ]

    def execute_kubectl(self, cmd: str)-> str:
        """execute kubectl command and return results"""
        cmd_parts= cmd.split()
        if self.context:
            cmd_parts= ['--context', self.context] + cmd_parts

        try:
            result= subprocess.run(
                ['kubectl'] + cmd_parts,
                capture_output=True,
                text=True
            )
            if result.returncode != 0:
                return f"Error: {result.stderr}"
            return result.stdout
        except Exception as ex:
            return f"Error: {str(ex)}"

    def send_messages(self, messages: List[Dict[str, Any]])-> str:
        response= self.client.models.generate_content(
            model=self.model_name,
            contents=messages,
            config= types.GenerateContentConfig(
                tools=self.tools, system_instruction="You are a Kubernetes expert, ready to help"
            )
        )

        part= response.candidates[0].content.parts[0]

        if part.function_call:
            fc= part.function_call
            
            messages.append({"role": "model", "parts": [part]})

            if fc.name == "kubectl":
                result= self.execute_kubectl(fc.args["cmd"])
                messages.append({
                    "role": "user",
                    "parts": [
                        types.Part(
                            function_response= types.FunctionResponse(
                                id=fc.id,
                                name=fc.name,
                                response={"result": result}
                            )
                        )
                    ]
                })

            return self.send_messages(messages)

        return response.text.strip()

    
