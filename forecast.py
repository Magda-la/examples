import os, secrets, subprocess, sys, time
from openai import OpenAI, APIConnectionError

key = secrets.token_hex(32)
env = {k: v for k, v in os.environ.items() if not k.startswith(("TF_", "OPENAI_"))}
server = subprocess.Popen([sys.executable, "-B", "adaptive.py", "18495"],
                          env={**env, "TF_API_KEY": key})
try:
    with OpenAI(base_url="http://127.0.0.1:18495/v1", api_key=key, max_retries=0) as client:
        for _ in range(100):
            if server.poll() is not None:
                raise RuntimeError("Check the server log and port 18495")
            try:
                client.models.list()
                break
            except APIConnectionError:
                time.sleep(0.1)
        else:
            raise TimeoutError("Core did not start")
        result = client.responses.create(
            model="tokenfoundry-1",
            input="Monthly orders: 2025-01: 12, 2025-02: 14, 2025-03: 16, "
                  "2025-04: 18, 2025-05: 20, 2025-06: 22, 2025-07: 24, 2025-08: 26. "
                  "What should we expect next month?",
        )
        print(result.output_text)
finally:
    server.terminate()
    server.wait(timeout=10)
