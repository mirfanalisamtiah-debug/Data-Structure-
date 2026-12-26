import tkinter as tk
from tkinter import ttk, messagebox
import time, os

BG="#101827"; PANEL="#19263a"; GOLD="#ffb52e"; CYAN="#42d9f5"; GREEN="#4be0a0"; WHITE="#f4f7ff"

class Node:
    def __init__(self, v):
        self.v=v; self.left=None; self.right=None

class App:
    def __init__(self, root):
        self.root=root; root.title("University of Layyah - DSA Visualizer")
        root.geometry("1100x720"); root.configure(bg=BG)
        self.stack=[]; self.queue=[]; self.circular=[None]*7; self.cf=0; self.cr=-1; self.cc=0
        self.priority=[]; self.linked=[]; self.tree=None; self.events=[]; self.step=0
        self.data=[42,18,67,9,31,55,24]; self.comparisons=0; self.moves=0
        self.splash()

    def splash(self):
        f=tk.Frame(self.root,bg=BG); f.pack(fill="both",expand=True)
        # University logo: keep university_of_layyah_logo.png beside this script.
        try:
            logo_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "university_of_layyah_logo.png")
            self.logo_img = tk.PhotoImage(file=logo_path)
            factor = max(1, self.logo_img.width() // 230)
            if factor > 1:
                self.logo_img = self.logo_img.subsample(factor, factor)
            tk.Label(f, image=self.logo_img, bg=BG).pack(pady=(24, 8))
        except Exception:
            tk.Label(f, text="UOL", bg=BG, fg=GOLD, font=("Arial", 30, "bold")).pack(pady=25)
        tk.Label(f,text="UNIVERSITY OF LAYYAH",bg=BG,fg=GOLD,font=("Arial",25,"bold")).pack(pady=12)
        tk.Label(f,text="PROJECT NAME",bg=BG,fg=CYAN).pack()
        tk.Label(f,text="Visualization of Data Structure Topic Really",bg=BG,fg=WHITE,font=("Arial",18,"bold")).pack(pady=8)
        tk.Label(f,text="Submitted By: Muhammad Irfan",bg=BG,fg=CYAN,font=("Arial",13)).pack(pady=12)
        tk.Label(f,text="Submitted To: Sir Hafiz Muhammad Arshad Shb",bg=BG,fg=CYAN,font=("Arial",13)).pack()
        tk.Button(f,text="START PROJECT",command=self.home,bg=GOLD,fg=BG,font=("Arial",12,"bold"),padx=25,pady=12).pack(pady=35)

    def clear(self):
        for w in self.root.winfo_children(): w.destroy()

    def home(self):
        self.clear()
        tk.Label(self.root,text="SELECT DATA STRUCTURE TOPIC",bg=BG,fg=GOLD,font=("Arial",20,"bold")).pack(pady=25)
        grid=tk.Frame(self.root,bg=BG); grid.pack(expand=True)
        topics=["Stack","Queue","Circular Queue","Priority Queue","Sorting","Searching","Linked List","Binary Tree"]
        for i,t in enumerate(topics):
            tk.Button(grid,text=t.upper(),command=lambda x=t:self.workspace(x),bg=PANEL,fg=WHITE,
                      activebackground=GOLD,font=("Arial",12,"bold"),width=22,height=3).grid(row=i//2,column=i%2,padx=12,pady=10)

    def workspace(self,t):
        self.clear(); self.topic=t
        ops={"Stack":["Push","Pop","Peek"],"Queue":["Enqueue","Dequeue","Front"],
        "Circular Queue":["Enqueue","Dequeue","Front"],"Priority Queue":["Insert","Remove Highest Priority","Peek"],
        "Sorting":["Bubble Sort","Selection Sort","Merge Sort","Quick Sort"],
        "Searching":["Linear Search","Binary Search"],"Linked List":["Insert at End","Insert at Beginning","Delete","Search","Traverse"],
        "Binary Tree":["Insert Values","Search","Inorder","Preorder","Postorder"]}
        top=tk.Frame(self.root,bg=BG); top.pack(fill="x",pady=10)
        tk.Button(top,text="← MENU",command=self.home).pack(side="left",padx=12)
        tk.Label(top,text=t.upper(),bg=BG,fg=GOLD,font=("Arial",18,"bold")).pack(side="left",padx=20)
        left=tk.Frame(self.root,bg=PANEL,padx=15,pady=15); left.pack(side="left",fill="y",padx=12,pady=10)
        right=tk.Frame(self.root,bg=PANEL,padx=10,pady=10); right.pack(side="left",fill="both",expand=True,padx=8,pady=10)
        self.op=tk.StringVar(value=ops[t][0]); ttk.Combobox(left,textvariable=self.op,values=ops[t],state="readonly",width=25).pack(pady=8)
        tk.Label(left,text="Numbers (comma separated)",bg=PANEL,fg=WHITE).pack(anchor="w")
        self.entry=tk.Entry(left,width=28); self.entry.pack(pady=5); self.entry.insert(0,"42,18,67,9,31,55,24")
        tk.Label(left,text="Value / Target / Priority",bg=PANEL,fg=WHITE).pack(anchor="w")
        self.target=tk.Entry(left,width=28); self.target.pack(pady=5); self.target.insert(0,"31")
        tk.Button(left,text="RUN",command=self.run,bg=GREEN,fg=BG,font=("Arial",11,"bold"),width=25).pack(pady=12)
        tk.Button(left,text="NEXT STEP",command=self.next,bg=CYAN,fg=BG,width=25).pack(pady=4)
        self.canvas=tk.Canvas(right,bg="#080f1b",highlightthickness=0); self.canvas.pack(fill="both",expand=True)
        self.status=tk.Label(right,text="Waiting...",bg=PANEL,fg=CYAN); self.status.pack(anchor="w")
        self.stats=tk.Label(right,text="Comparisons: 0 | Moves: 0",bg=PANEL,fg=WHITE); self.stats.pack(anchor="w",pady=6)
        self.draw()

    def vals(self):
        try: return [int(x.strip()) for x in self.entry.get().split(",") if x.strip()]
        except: raise ValueError("Enter integers separated by commas.")

    def add(self,a,msg,active=()):
        self.events.append((a[:],msg,tuple(active)))

    def run(self):
        self.events=[]; self.step=0; self.comparisons=0; self.moves=0; op=self.op.get()
        try:
            if self.topic=="Sorting": self.sort(op,self.vals())
            elif self.topic=="Searching": self.search(op,self.vals(),int(self.target.get()))
            elif self.topic=="Stack": self.stackop(op)
            elif self.topic=="Queue": self.queueop(op)
            elif self.topic=="Circular Queue": self.cqop(op)
            elif self.topic=="Priority Queue": self.pqop(op)
            elif self.topic=="Linked List": self.llop(op)
            else: self.treeop(op)
        except Exception as e: messagebox.showerror("Error",str(e)); return
        self.next()

    def sort(self,op,a):
        if not a: raise ValueError("Enter data first.")
        n=len(a)
        if op=="Bubble Sort":
            for i in range(n):
                for j in range(n-i-1):
                    self.comparisons+=1; self.add(a,f"Compare {a[j]} and {a[j+1]}",(j,j+1))
                    if a[j]>a[j+1]: a[j],a[j+1]=a[j+1],a[j]; self.moves+=1; self.add(a,"Swap values",(j,j+1))
        elif op=="Selection Sort":
            for i in range(n):
                m=i
                for j in range(i+1,n):
                    self.comparisons+=1
                    if a[j]<a[m]: m=j
                    self.add(a,"Find minimum",(m,j))
                a[i],a[m]=a[m],a[i]; self.moves+=1; self.add(a,"Place minimum",(i,))
        elif op=="Merge Sort":
            def merge(lo,hi):
                if hi-lo<2:return
                mid=(lo+hi)//2; merge(lo,mid); merge(mid,hi)
                L=a[lo:mid]; R=a[mid:hi]; i=j=0; out=[]
                while i<len(L) and j<len(R):
                    self.comparisons+=1
                    if L[i]<R[j]:out.append(L[i]);i+=1
                    else:out.append(R[j]);j+=1
                    a[lo:hi]=out+L[i:]+R[j:];self.add(a,"Merge sections",range(lo,hi))
                a[lo:hi]=out+L[i:]+R[j:];self.moves+=1
            merge(0,n)
        else:
            def quick(lo,hi):
                if lo>=hi:return
                pivot=a[hi];i=lo
                for j in range(lo,hi):
                    self.comparisons+=1;self.add(a,f"Compare with pivot {pivot}",(j,hi))
                    if a[j]<=pivot:a[i],a[j]=a[j],a[i];i+=1;self.moves+=1
                a[i],a[hi]=a[hi],a[i];self.add(a,"Pivot positioned",(i,))
                quick(lo,i-1);quick(i+1,hi)
            quick(0,n-1)
        self.add(a,"SORTING COMPLETED")

    def search(self,op,a,target):
        if op=="Binary Search": a.sort(); lo=0;hi=len(a)-1
        else: lo=0;hi=len(a)-1
        if op=="Binary Search":
            while lo<=hi:
                m=(lo+hi)//2;self.comparisons+=1;self.add(a,f"Middle value {a[m]}",(m,))
                if a[m]==target:self.add(a,f"FOUND at index {m}",(m,));return
                if a[m]<target:lo=m+1
                else:hi=m-1
        else:
            for i,v in enumerate(a):
                self.comparisons+=1;self.add(a,f"Check index {i}",(i,))
                if v==target:self.add(a,f"FOUND at index {i}",(i,));return
        self.add(a,"VALUE NOT FOUND")

    def stackop(self,op):
        if op=="Push":self.stack.append(int(self.target.get()))
        elif op=="Pop":
            if not self.stack:raise ValueError("Stack empty")
            self.stack.pop()
        elif not self.stack:raise ValueError("Stack empty")
        self.add(self.stack,"Stack: TOP is last item")

    def queueop(self,op):
        if op=="Enqueue":self.queue.append(int(self.target.get()))
        elif op=="Dequeue":
            if not self.queue:raise ValueError("Queue empty")
            self.queue.pop(0)
        elif not self.queue:raise ValueError("Queue empty")
        self.add(self.queue,"Queue: FRONT is first item")

    def cqop(self,op):
        if op=="Enqueue":
            if self.cc==7:raise ValueError("Circular queue full")
            self.cr=(self.cr+1)%7;self.circular[self.cr]=int(self.target.get());self.cc+=1
        elif op=="Dequeue":
            if not self.cc:raise ValueError("Circular queue empty")
            self.circular[self.cf]=None;self.cf=(self.cf+1)%7;self.cc-=1
            if not self.cc:self.cf=0;self.cr=-1
        elif not self.cc:raise ValueError("Circular queue empty")
        self.add([x for x in self.circular if x is not None],"Circular queue (7 slots)")

    def pqop(self,op):
        if op=="Insert":self.priority.append((int(self.target.get()),int(self.entry.get().split(",")[0])));self.priority.sort()
        elif op=="Remove Highest Priority":
            if not self.priority:raise ValueError("Priority queue empty")
            self.priority.pop(0)
        elif not self.priority:raise ValueError("Priority queue empty")
        self.add([f"{v}:P{p}" for p,v in self.priority],"Smaller priority number = higher priority")

    def llop(self,op):
        v=int(self.target.get())
        if op=="Insert at End":self.linked.append(v)
        elif op=="Insert at Beginning":self.linked.insert(0,v)
        elif op=="Delete":
            if v not in self.linked:raise ValueError("Value not found")
            self.linked.remove(v)
        elif op=="Search":self.add(self.linked,"Found" if v in self.linked else "Not found");return
        self.add(self.linked,"Singly linked list: node → node → NULL")

    def bstinsert(self,n,v):
        if n is None:return Node(v)
        if v<n.v:n.left=self.bstinsert(n.left,v)
        elif v>n.v:n.right=self.bstinsert(n.right,v)
        return n

    def treewalk(self,n,order,out):
        if not n:return
        if order=="Preorder":out.append(n.v)
        self.treewalk(n.left,order,out)
        if order=="Inorder":out.append(n.v)
        self.treewalk(n.right,order,out)
        if order=="Postorder":out.append(n.v)

    def treeop(self,op):
        if op=="Insert Values":
            for v in self.vals():self.tree=self.bstinsert(self.tree,v);self.add(self.inorder(),"Inserted BST node")
        elif op=="Search":
            v=int(self.target.get());n=self.tree
            while n and n.v!=v:n=n.left if v<n.v else n.right
            self.add(self.inorder(),"Found" if n else "Not found")
        else:
            out=[];self.treewalk(self.tree,op,out);self.add(out,op+" traversal")

    def inorder(self):
        a=[];self.treewalk(self.tree,"Inorder",a);return a

    def draw_tree(self):
        self.canvas.delete("all");w=self.canvas.winfo_width();h=self.canvas.winfo_height()
        def show(n,x,y,dx):
            if not n:return
            if n.left:self.canvas.create_line(x,y,x-dx,y+65,fill=CYAN,width=2);show(n.left,x-dx,y+65,dx/2)
            if n.right:self.canvas.create_line(x,y,x+dx,y+65,fill=CYAN,width=2);show(n.right,x+dx,y+65,dx/2)
            self.canvas.create_oval(x-20,y-20,x+20,y+20,fill=CARD,outline=GOLD,width=2)
            self.canvas.create_text(x,y,text=str(n.v),fill=WHITE)
        show(self.tree,w/2,55,w/4)

    def draw(self,arr=None,active=()):
        self.canvas.delete("all")
        if self.topic=="BINARY TREE":self.draw_tree();return
        if arr is None:
            arr={"STACK":self.stack,"QUEUE":self.queue,"CIRCULAR QUEUE":[x for x in self.circular if x is not None],
                 "PRIORITY QUEUE":[f"{v}(P{p})" for p,v in self.priority],"LINKED LIST":self.linked}.get(self.topic,self.data)
        if not arr:self.canvas.create_text(300,180,text="Empty structure",fill=WHITE);return
        if self.topic in ("SORTING","SEARCHING"):
            nums=list(map(int,arr));lo=min(nums);hi=max(nums);span=max(1,hi-lo);w=max(500,self.canvas.winfo_width());h=max(300,self.canvas.winfo_height());pts=[]
            for i,v in enumerate(nums):
                x=45+i*(w-90)/max(1,len(nums)-1);y=h-55-(v-lo)/span*(h-110);pts.extend((x,y))
            if len(nums)>1:self.canvas.create_line(*pts,fill=CYAN,width=3,smooth=True)
            for i,v in enumerate(nums):
                x=45+i*(w-90)/max(1,len(nums)-1);y=h-55-(v-lo)/span*(h-110)
                self.canvas.create_oval(x-7,y-7,x+7,y+7,fill=GOLD if i in active else GREEN,outline=WHITE)
                self.canvas.create_text(x,y-18,text=str(v),fill=WHITE)
            self.canvas.create_text(15,15,text=f"HIGH {hi}  /  LOW {lo}",fill=GOLD,anchor="nw")
        else:
            w=max(500,self.canvas.winfo_width());bw=min(90,(w-60)/len(arr)-8);x=(w-(len(arr)*bw+(len(arr)-1)*8))/2;y=self.canvas.winfo_height()/2
            for v in arr:
                self.canvas.create_rectangle(x,y-25,x+bw,y+25,fill=CARD,outline=CYAN,width=2)
                self.canvas.create_text(x+bw/2,y,text=str(v),fill=WHITE);x+=bw+8

    def next(self):
        if self.step>=len(self.events):return
        arr,msg,active=self.events[self.step];self.draw(arr,active);self.status.config(text=f"Step {self.step+1}/{len(self.events)}: {msg}")
        self.step+=1;self.stats.config(text=f"Comparisons: {self.comparisons} | Moves: {self.moves}")

if __name__=="__main__":
    root=tk.Tk();App(root);root.mainloop()
