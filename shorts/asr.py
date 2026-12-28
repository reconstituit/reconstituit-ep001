"""Transcrie sunetul final al montajelor verticale (control de inteligibilitate)."""
import sys,glob,wave,subprocess,numpy as np
from faster_whisper import WhisperModel
m=WhisperModel("large-v3",compute_type="int8"); f=sorted(glob.glob("shorts/*.m4a"))[int(sys.argv[1])]
import av
c=av.open(f); r=av.AudioResampler("s16","mono",16000); a=np.concatenate([q.to_ndarray().ravel() for x in c.decode(audio=0) for q in r.resample(x)]).astype(np.float32)/32768
s,_=m.transcribe(a,language="ro",beam_size=5); t="\n".join(f"{x.start:.1f} {x.text.strip()}" for x in s); print(t); open(f"out/asr_{sys.argv[1]}.txt","w").write(t)
