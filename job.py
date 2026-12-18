import subprocess
cmd = "python3 -c 'import torch;print(\"TORCH\",torch.cuda.is_available(),torch.version.cuda)' 2>&1 | tail -3; ls -l /dev/nvidia* 2>&1; env | grep -i nvidia"
out = subprocess.run(["bash","-c",cmd],capture_output=True,text=True).stdout
for l in out.splitlines(): print("Error DBG", l)
