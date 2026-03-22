import os, sys
from groq import Groq
from dotenv import load_dotenv
load_dotenv()
def c(t,col): cols={"c":"\033[96m","g":"\033[92m","y":"\033[93m","r":"\033[91m","x":"\033[0m"}; return cols[col]+t+cols["x"]
def run():
    key=os.getenv("GROQ_API_KEY")
    if not key: print(c("ERROR: set $env:GROQ_API_KEY first","r")); sys.exit(1)
    client=Groq(api_key=key)
    print(c("\n=== AI Chatbot (Groq Free) ===\n","c"))
    msgs=[{"role":"system","content":"You are a helpful assistant. Plain text only."}]
    while True:
        try: u=input(c("You: ","c")).strip()
        except: print(c("Bye!","y")); break
        if not u: continue
        if u=="/exit": print(c("Bye!","y")); break
        if u=="/clear": msgs=msgs[:1]; print(c("Cleared!","y")); continue
        msgs.append({"role":"user","content":u})
        try:
            print(c("Assistant: ","g"),end="",flush=True)
            s=client.chat.completions.create(model="llama-3.3-70b-versatile",messages=msgs,stream=True,max_tokens=1024)
            r=""
            for chunk in s:
                d=chunk.choices[0].delta
                if d.content: print(d.content,end="",flush=True); r+=d.content
            print("\n"); msgs.append({"role":"assistant","content":r})
        except Exception as e: print(c(f"ERROR: {e}","r")); msgs.pop()
run()
