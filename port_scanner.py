import socket
from datetime import datetime
import threading
from concurrent.futures import ThreadPoolExecutor
import json

plock = threading.Lock()
opp=[]
def grab_banner(s,cybip,port):
    try:
        if port in [80,8080]:
            req=f"HEAD / HTTP/1.1\r\nHost: {cybip}\r\n\r\n"
            s.send(req.encode())
            rep=s.recv(1024).decode(errors="ignore")
            for l in rep.splitlines():
                if l.lower().startswith("server:"):
                    return l.strip()
            return rep.split("\r\n")[0].strip()
        bannner=s.recv(1024).decode(errors="ignore").strip()
        return banner if banner else "No banner"
    except:
        return "no banner"
def scan_port(cybip,port):
    try:
        s=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
        s.settimeout(1.0)
        res=s.connect_ex((cybip,port))
        if res==0:
            try:
                sv=socket.getservbyport(port)
            except:
                sv="not difend"
            banner=grab_banner(s,cybip,port)
            with plock:
                print(f"port {port:<5} open {sv} banner: {banner}")
                opp.append({"port":port,"service":sv,"banner":banner})
        s.close()
    except:
        pass
def save_resulta(cyble,cybip,res,file):
    res.sort(key=lambda x:x["port"])
    timestamp=datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    scyble=cyble.replace(".","_")
    if file =="json":
        fn=f"scan_{scyble}_{timestamp}.json"
        report={"target":cyble,"ip":cybip,"scan_date":datetime.now().strftime("%Y-%m-%d_%H-%M-%S"),"open_ports":res}
        with open(fn,"w",encoding="utf-8") as f:
            json.dump(report,f,ident=4,ensure_ascii=False)
        print(f"result saved in {fn}")
    elif file=="txt":
        fn=f"scan_{scyble}_{timestamp}.txt"
        with open(fn,"w",encoding="utf-8") as f:
            f.write("="*60+"\n")
            f.write(f"rapport de scan Ports\n")
            f.write(f"target: {cyble} {cybip}\n")
            f.write(f"scan date: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}\n")
            f.write(f"les ports ouverts: {len(res)}\n")
            f.write("="*60+"\n")
            for i in res:
                f.write(f"port {i['port']:<5} open {i['service']} banner: {i['banner']}\n")
        print(f"result saved in {fn}")

def main():
    cyble=input("sasir nom de domaine ou adresse ip")
    try:    
        cybip=socket.gethostbyname(cyble)
    except socket.gaierror:
        print("nom de domaine est invalide")
        return
    print("-"*65)
    print(f"scan rapide {cybip}")
    print(f"time {datetime.now().strftime("%H:%M:%S")}")
    print("-"*65)
    with ThreadPoolExecutor(max_workers=100) as executor:
        for p in range(1,1025):
            executor.submit(scan_port,cybip,p)
    print("-"*65)
    print(f"scan over {len(opp)} open ports")
    if opp:
        ch=input("vouler vous sauvgarde txt ou json")
        if ch in ["txt","json"]:
            save_resulta(cyble,cybip,opp,ch)

if __name__=="__main__":
    main()
         
