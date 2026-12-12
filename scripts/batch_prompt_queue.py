import json
import urllib.request
import argparse
from pathlib import Path

# This script functions as the worker-sower to distribute animation prompts
# to the ComfyUI API for generation.

def queue_prompt(prompt_workflow):
    p = {"prompt": prompt_workflow}
    data = json.dumps(p).encode('utf-8')
    req = urllib.request.Request("http://127.0.0.1:8188/prompt", data=data)
    try:
        response = urllib.request.urlopen(req)
        return json.loads(response.read())
    except Exception as e:
        print(f"Error queueing prompt: {e}")
        return None

def main():
    parser = argparse.ArgumentParser(description="Worker-sower for batch processing AnimateDiff prompts")
    parser.add_argument("--prompts", type=str, required=True, help="JSON file containing a list of prompts")
    parser.add_argument("--workflow", type=str, required=True, help="Base ComfyUI workflow JSON to inject prompts into")
    args = parser.parse_args()

    prompts_file = Path(args.prompts)
    workflow_file = Path(args.workflow)

    if not prompts_file.exists() or not workflow_file.exists():
        print("Error: Prompts or workflow file not found.")
        return

    with open(prompts_file, "r") as f:
        prompts = json.load(f)

    with open(workflow_file, "r") as f:
        base_workflow = json.load(f)

    for i, prompt_text in enumerate(prompts):
        print(f"Processing prompt {i+1}/{len(prompts)}...")

        # Note: This requires mapping the specific node IDs based on the actual workflow.
        # Below is a generic way to find the text prompt node (CLIPTextEncode).
        workflow = base_workflow.copy()

        for node_id, node in workflow.items():
            if node.get("class_type") == "CLIPTextEncode" and "positive" in node.get("title", "").lower():
                node["inputs"]["text"] = prompt_text
            # Replace basic CLIPTextEncode text
            elif node.get("class_type") == "CLIPTextEncode" and "text" in node.get("inputs", {}):
                node["inputs"]["text"] = prompt_text

        queue_prompt(workflow)
        print(f"Prompt {i+1} sent to ComfyUI via worker-sower queue.")

if __name__ == "__main__":
    main()
