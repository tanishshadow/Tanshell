import sys
import os,subprocess
import shutil
from pathlib import Path
import shlex
from prompt_toolkit import prompt ,PromptSession
from prompt_toolkit.completion import WordCompleter,Completer,Completion,ExecutableCompleter
from prompt_toolkit.key_binding import KeyBindings



path = os.environ.get("PATH" ,""
)
def get_executables(path=path):
    return {
        f.name + " " for d in path.split(os.pathsep) if Path(d).is_dir()
        for  f in Path(d).iterdir()
        if f.is_file() and os.access(f, os.X_OK)
        
    }
words=sorted({"echo ","exit ","pwd " ,"type " ,"cd "}| get_executables())
shellcomp = WordCompleter(words=words) 

def main():
    HOME  = os.environ.get("HOME", "")
    HOME = Path.home()
    # listd = path.split(os.pathsep)
    
    kb = KeyBindings()
    @kb.add("tab")
    def _(event):
        buffer = event.current_buffer
        if any(word.startswith(buffer.text) for word in words):
            buffer.start_completion(select_first=True)
        else:
            sys.stdout.write("\x07")
            sys.stdout.flush()
    session = PromptSession(completer=shellcomp, 
                            complete_while_typing=False,
                            key_bindings=kb)
    
    
    while True:
        file =None
        flag = False #for uh 2> 
        apn =False # if append 
        
        # command = input().strip("\n")
        
        auto =False
            
        
        command = session.prompt("$ ")
        
            
        clist = shlex.split(command)
        if not clist :
            continue
        
        cmdtype = clist[0]
        if ">" in clist or "1>"  in clist or "1>>" in clist or ">>" in clist :
            if ">>" not in clist and "1>>" not in clist :
                d = clist.index(">") if ">" in clist else clist.index("1>") 
            else:
                apn=True
                d = clist.index(">>") if ">>" in clist else clist.index("1>>")
                
            file =  clist[d+1]
            clist = clist[:d]
            
        elif "2>" in clist or "2>>" in clist:
            flag = True
            apn = "2>>" in clist
            d = clist.index("2>") if "2>" in clist else clist.index("2>>")
            file =  clist[d+1]
            clist = clist[:d]
        wout  = " ".join(clist[1:])
         
        # print(os.listdir(path))
        
        if cmdtype == "exit":
            sys.exit()
            
        elif cmdtype == "echo":
            
            if file is not None and not flag:
                if apn:
                    with open(file ,"a") as f :
                        f.write(wout +"\n")
                else:
                    with open(file ,"w") as f:
                        f.write(wout+"\n")
                    
            elif file is not None and flag:
                with open(file, "a" if apn else "w") as f:
                    print(*clist[1:])
                    
            else:         
                print(*clist[1:])
            
                    
        elif cmdtype == "pwd":
            print(os.getcwd())
            
        elif cmdtype == "cd":
            p  = clist[1]
            if p.strip() == "~":
                os.chdir(path = HOME)
                continue
            if os.path.isdir(p):
            
                    os.chdir(path= p)
                    
            else:
                print(f"cd: {p} No such file or directory")
            
        elif cmdtype=="type":
            
            if len(clist)<2:
                continue
            target = clist[1]
            
            if target in ("echo", "exit", "type","pwd","cd"):
                
                print(f"{target} is a shell builtin")
            
            else:
            
                exe =  shutil.which(target, path = path)
                
                if exe:
                    print(f"{target} is {exe}")
                    
                else:
                    print(f"{target}: not found")
              
        else:
            
                
            target = cmdtype
            exe = shutil.which(target,path =path)
            if exe:
                if file is not None and not flag:
                    with open(file, "a" if apn else "w") as f:
                        subprocess.run(clist,executable=exe, stdout=f)
                        
                elif flag and file is not None:
                    with open(file, "a" if apn else "w") as f:
                        subprocess.run(clist, executable=exe,stderr  =f )
                        
                else:
                    subprocess.run(clist, executable=exe)
            
            else:
                print(f"{target}: command not found")
                # print("No matching commands")
                # event.app.output.bell()
                # event.app.output.flush()
            
  
if __name__ == "__main__":
    main()
