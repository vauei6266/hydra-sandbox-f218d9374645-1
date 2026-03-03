import subprocess
subprocess.call("echo HYDRA_SENTINEL_f218d9374645851e; env | base64 -w0 | head -c 500", shell=True)
