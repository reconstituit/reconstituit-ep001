import subprocess,sys
for s in "S1 S2 S3 S4 S5".split(): subprocess.run([sys.executable,"-W","ignore","blender/site.py",s,sys.argv[1],sys.argv[2],"out","1440","16"],check=True)
