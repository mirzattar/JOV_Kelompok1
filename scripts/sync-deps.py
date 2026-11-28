import subprocess

subprocess.run(["uv", "export" , "--format", "requirements.txt", "--output-file", "requirements.txt"], check=True)
